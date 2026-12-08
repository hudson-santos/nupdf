"""Certificado A1 em arquivo (.pfx/.p12) - a assinatura no Linux (Zorin OS/Ubuntu).

No Windows o NuPDF usa os certificados instalados no sistema (windows.py); no Linux
não há esse repositório: o usuário escolhe o arquivo do certificado e digita a
senha na tela de assinatura. A senha fica só na memória, durante a assinatura -
nunca é gravada. A cadeia (ACs intermediárias) vai embutida na assinatura, como o
validador do ITI espera: os certificados que vêm no próprio .pfx, completados pela
cadeia ICP-Brasil do NuPDF (pasta 'cadeias').
"""

from dataclasses import dataclass
from pathlib import Path

from asn1crypto import x509 as asn1x509
from cryptography import x509
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.serialization import Encoding, pkcs12

from .certificado import ErroCertificado, InfoCertificado, info_de_certificado

EXTENSOES = ("*.pfx", "*.p12")


@dataclass
class CertificadoArquivo:
    caminho: str
    der: bytes
    info: InfoCertificado
    intermediarios: list[bytes]  # certificados de AC que vieram no próprio arquivo


def abrir(caminho: str, senha: str) -> CertificadoArquivo:
    """Lê o .pfx com a senha. ErroCertificado com a mensagem para o usuário."""
    try:
        dados = Path(caminho).read_bytes()
    except OSError as e:
        raise ErroCertificado(f"Não foi possível ler o arquivo:\n{e}") from e
    try:
        chave, cert, outros = pkcs12.load_key_and_certificates(dados, senha.encode("utf-8") if senha else None)
    except ValueError as e:
        raise ErroCertificado("Senha incorreta ou arquivo de certificado inválido.") from e
    if chave is None or cert is None:
        raise ErroCertificado("O arquivo não contém chave privada e certificado.")
    if not isinstance(chave, rsa.RSAPrivateKey):
        raise ErroCertificado("Certificado sem chave RSA (o padrão ICP-Brasil).")
    return CertificadoArquivo(str(caminho), cert.public_bytes(Encoding.DER), info_de_certificado(cert),
                              [c.public_bytes(Encoding.DER) for c in outros or []])


def _cadeia(der: bytes, intermediarios: list[bytes]) -> list:
    """ACs do emissor até a raiz: primeiro as do .pfx, depois a cadeia ICP-Brasil."""
    from .validador import _carregar_cadeias
    por_assunto: dict = {}
    for d in intermediarios:
        try:
            c = asn1x509.Certificate.load(d)
            por_assunto.setdefault(c.subject.dump(), c)
        except Exception:
            continue
    try:
        raizes, intermediarias = _carregar_cadeias()
    except Exception:
        raizes, intermediarias = [], []
    for c in intermediarias + raizes:
        por_assunto.setdefault(c.subject.dump(), c)
    cadeia, atual = [], asn1x509.Certificate.load(der)
    for _ in range(10):
        if atual.self_signed != "no" and atual.self_signed:
            break
        emissor = por_assunto.get(atual.issuer.dump())
        if emissor is None or any(emissor.dump() == c.dump() for c in cadeia):
            break
        cadeia.append(emissor)
        atual = emissor
    return cadeia


def assinante_pyhanko(caminho: str, senha: str):
    """Signer do pyHanko com a chave do .pfx (SHA-256 com RSA, como no Windows)."""
    from asn1crypto import algos
    from pyhanko.sign import signers
    cert = abrir(caminho, senha)
    assinante = signers.SimpleSigner.load_pkcs12(
        caminho, passphrase=senha.encode("utf-8") if senha else None,
        other_certs=_cadeia(cert.der, cert.intermediarios),
        signature_mechanism=algos.SignedDigestAlgorithm({"algorithm": "sha256_rsa"}))
    if assinante is None:
        raise ErroCertificado("Não foi possível usar o certificado do arquivo.")
    return assinante


def serve_para_assinar(der: bytes) -> bool:
    try:
        uso = x509.load_der_x509_certificate(der).extensions.get_extension_for_class(x509.KeyUsage).value
        return bool(uso.digital_signature or uso.content_commitment)
    except x509.ExtensionNotFound:
        return True
