"""مولّد تلقائياً — مكتبة libnacl لـ APL.

مكتبة libnacl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libnacl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBNACL_FUNCS = {
    "ليبناكل_أساس_أساس_مفتاح": "libnacl.base.BaseKey",
    "ليبناكل_أساس_أساس_مفتاح_ساف": "libnacl.base.BaseKey.save",
    "ليبناكل_أساس_أساس_مفتاح_فور_جسون": "libnacl.base.BaseKey.for_json",
    "ليبناكل_أساس_أساس_مفتاح_هيكس_بك": "libnacl.base.BaseKey.hex_pk",
    "ليبناكل_أساس_أساس_مفتاح_هيكس_سك": "libnacl.base.BaseKey.hex_sk",
    "ليبناكل_أساس_أساس_مفتاح_هيكس_سيد": "libnacl.base.BaseKey.hex_seed",
    "ليبناكل_أساس_أساس_مفتاح_هيكس_فك": "libnacl.base.BaseKey.hex_vk",
    "ليبناكل_أساس_أساس_مفتاح_هيكس_كس_بك": "libnacl.base.BaseKey.hex_kx_pk",
    "ليبناكل_أساس_أساس_مفتاح_هيكس_كس_سك": "libnacl.base.BaseKey.hex_kx_sk",
    "ليبناكل_ايد_AEAD": "libnacl.aead.AEAD",
    "ليبناكل_ايد_AEAD_ايسجكم": "libnacl.aead.AEAD_AESGCM",
    "ليبناكل_ايد_AEAD_تشاتشا": "libnacl.aead.AEAD_CHACHA",
    "ليبناكل_ايد_AEAD_ديكريبت": "libnacl.aead.AEAD.decrypt",
    "ليبناكل_ايد_AEAD_ديكريبت_ونباكيد": "libnacl.aead.AEAD.decrypt_unpacked",
    "ليبناكل_ايد_AEAD_كستشاتشا": "libnacl.aead.AEAD_XCHACHA",
    "ليبناكل_ايد_AEAD_وس_ايسجكم": "libnacl.aead.AEAD.useAESGCM",
    "ليبناكل_ايد_AEAD_وس_كستشاتشا": "libnacl.aead.AEAD.useXCHACHA",
    "ليبناكل_ايد_AEAD_ينكريبت": "libnacl.aead.AEAD.encrypt",
    "ليبناكل_بايتات_يق": "libnacl.bytes_eq",
    "ليبناكل_بلاك_بلاك_2_ب": "libnacl.blake.Blake2b",
    "ليبناكل_بلاك_بلاك_2_ب_2": "libnacl.blake.blake2b",
    "ليبناكل_بلاك_بلاك_2_ب_ديجيست": "libnacl.blake.Blake2b.digest",
    "ليبناكل_بلاك_بلاك_2_ب_هيكسديجيست": "libnacl.blake.Blake2b.hexdigest",
    "ليبناكل_بوبليك_بوبليك_مفتاح": "libnacl.public.PublicKey",
    "ليبناكل_بوبليك_بوكس": "libnacl.public.Box",
    "ليبناكل_بوبليك_بوكس_ديكريبت": "libnacl.public.Box.decrypt",
    "ليبناكل_بوبليك_بوكس_ينكريبت": "libnacl.public.Box.encrypt",
    "ليبناكل_بوبليك_سيكريت_مفتاح": "libnacl.public.SecretKey",
    "ليبناكل_دوال_دوال_سيكريت": "libnacl.dual.DualSecret",
    "ليبناكل_دوال_دوال_سيكريت_سيجن": "libnacl.dual.DualSecret.sign",
    "ليبناكل_دوال_دوال_سيكريت_سيجناتور": "libnacl.dual.DualSecret.signature",
    "ليبناكل_راندومبيتيس": "libnacl.randombytes",
    "ليبناكل_راندومبيتيس_أغلق": "libnacl.randombytes_close",
    "ليبناكل_راندومبيتيس_بوف": "libnacl.randombytes_buf",
    "ليبناكل_راندومبيتيس_بوف_ديتيرمينيستيك": "libnacl.randombytes_buf_deterministic",
    "ليبناكل_راندومبيتيس_ستير": "libnacl.randombytes_stir",
    "ليبناكل_راندومبيتيس_عشوائي": "libnacl.randombytes_random",
    "ليبناكل_راندومبيتيس_ونيفورم": "libnacl.randombytes_uniform",
    "ليبناكل_سوديوم_فيرسيون_نص": "libnacl.sodium_version_string",
    "ليبناكل_سوديوم_ليبراري_فيرسيون_ماجور": "libnacl.sodium_library_version_major",
    "ليبناكل_سوديوم_ليبراري_فيرسيون_مينور": "libnacl.sodium_library_version_minor",
    "ليبناكل_سيجن_سيجنير": "libnacl.sign.Signer",
    "ليبناكل_سيجن_سيجنير_سيجن": "libnacl.sign.Signer.sign",
    "ليبناكل_سيجن_سيجنير_سيجناتور": "libnacl.sign.Signer.signature",
    "ليبناكل_سيجن_فيريفير": "libnacl.sign.Verifier",
    "ليبناكل_سيجن_فيريفير_فيريفي": "libnacl.sign.Verifier.verify",
    "ليبناكل_سيكريت_سيكريت_بوكس": "libnacl.secret.SecretBox",
    "ليبناكل_سيكريت_سيكريت_بوكس_ديكريبت": "libnacl.secret.SecretBox.decrypt",
    "ليبناكل_سيكريت_سيكريت_بوكس_ينكريبت": "libnacl.secret.SecretBox.encrypt",
    "ليبناكل_سيكريت_يسي_سيكريت_بوكس_يسي": "libnacl.secret_easy.SecretBoxEasy",
    "ليبناكل_سيكريت_يسي_سيكريت_بوكس_يسي_ديكريبت": "libnacl.secret_easy.SecretBoxEasy.decrypt",
    "ليبناكل_سيكريت_يسي_سيكريت_بوكس_يسي_ينكريبت": "libnacl.secret_easy.SecretBoxEasy.encrypt",
    "ليبناكل_سيليد_سيليد_بوكس": "libnacl.sealed.SealedBox",
    "ليبناكل_سيليد_سيليد_بوكس_ديكريبت": "libnacl.sealed.SealedBox.decrypt",
    "ليبناكل_سيليد_سيليد_بوكس_ينكريبت": "libnacl.sealed.SealedBox.encrypt",
    "ليبناكل_كريبت_خطأ": "libnacl.CryptError",
    "ليبناكل_كريبتو_اوث": "libnacl.crypto_auth",
    "ليبناكل_كريبتو_اوث_فيريفي": "libnacl.crypto_auth_verify",
    "ليبناكل_كريبتو_ايد_ايس_256_جكم_ديكريبت": "libnacl.crypto_aead_aes256gcm_decrypt",
    "ليبناكل_كريبتو_ايد_ايس_256_جكم_ينكريبت": "libnacl.crypto_aead_aes256gcm_encrypt",
    "ليبناكل_كريبتو_ايد_تشاتشا_20_بولي_1305_يتف_ديكريبت": "libnacl.crypto_aead_chacha20poly1305_ietf_decrypt",
    "ليبناكل_كريبتو_ايد_تشاتشا_20_بولي_1305_يتف_ينكريبت": "libnacl.crypto_aead_chacha20poly1305_ietf_encrypt",
    "ليبناكل_كريبتو_ايد_كستشاتشا_20_بولي_1305_يتف_ديكريبت": "libnacl.crypto_aead_xchacha20poly1305_ietf_decrypt",
    "ليبناكل_كريبتو_ايد_كستشاتشا_20_بولي_1305_يتف_ينكريبت": "libnacl.crypto_aead_xchacha20poly1305_ietf_encrypt",
    "ليبناكل_كريبتو_بوكس": "libnacl.crypto_box",
    "ليبناكل_كريبتو_بوكس_افتح": "libnacl.crypto_box_open",
    "ليبناكل_كريبتو_بوكس_افتح_افتيرنم": "libnacl.crypto_box_open_afternm",
    "ليبناكل_كريبتو_بوكس_افتح_يسي": "libnacl.crypto_box_open_easy",
    "ليبناكل_كريبتو_بوكس_افتح_يسي_افتيرنم": "libnacl.crypto_box_open_easy_afternm",
    "ليبناكل_كريبتو_بوكس_افتيرنم": "libnacl.crypto_box_afternm",
    "ليبناكل_كريبتو_بوكس_بيفورينم": "libnacl.crypto_box_beforenm",
    "ليبناكل_كريبتو_بوكس_سيد_كيبير": "libnacl.crypto_box_seed_keypair",
    "ليبناكل_كريبتو_بوكس_سيل": "libnacl.crypto_box_seal",
    "ليبناكل_كريبتو_بوكس_سيل_افتح": "libnacl.crypto_box_seal_open",
    "ليبناكل_كريبتو_بوكس_كيبير": "libnacl.crypto_box_keypair",
    "ليبناكل_كريبتو_بوكس_يسي": "libnacl.crypto_box_easy",
    "ليبناكل_كريبتو_بوكس_يسي_افتيرنم": "libnacl.crypto_box_easy_afternm",
    "ليبناكل_كريبتو_تدفق": "libnacl.crypto_stream",
    "ليبناكل_كريبتو_تدفق_كسور": "libnacl.crypto_stream_xor",
    "ليبناكل_كريبتو_جينيريتشاش": "libnacl.crypto_generichash",
    "ليبناكل_كريبتو_سكالارمولت_أساس": "libnacl.crypto_scalarmult_base",
    "ليبناكل_كريبتو_سيجن": "libnacl.crypto_sign",
    "ليبناكل_كريبتو_سيجن_افتح": "libnacl.crypto_sign_open",
    "ليبناكل_كريبتو_سيجن_ديتاتشيد": "libnacl.crypto_sign_detached",
    "ليبناكل_كريبتو_سيجن_سيد_كيبير": "libnacl.crypto_sign_seed_keypair",
    "ليبناكل_كريبتو_سيجن_فيريفي_ديتاتشيد": "libnacl.crypto_sign_verify_detached",
    "ليبناكل_كريبتو_سيجن_كيبير": "libnacl.crypto_sign_keypair",
    "ليبناكل_كريبتو_سيجن_يد_25519_بك_إلى_كورف_25519": "libnacl.crypto_sign_ed25519_pk_to_curve25519",
    "ليبناكل_كريبتو_سيجن_يد_25519_سك_إلى_بك": "libnacl.crypto_sign_ed25519_sk_to_pk",
    "ليبناكل_كريبتو_سيجن_يد_25519_سك_إلى_سيد": "libnacl.crypto_sign_ed25519_sk_to_seed",
    "ليبناكل_كريبتو_سيجن_يد_25519_سك_إلى_كورف_25519": "libnacl.crypto_sign_ed25519_sk_to_curve25519",
    "ليبناكل_كريبتو_سيجن_يد_25519_كيبير": "libnacl.crypto_sign_ed25519_keypair",
    "ليبناكل_كريبتو_سيكريتبوكس": "libnacl.crypto_secretbox",
    "ليبناكل_كريبتو_سيكريتبوكس_افتح": "libnacl.crypto_secretbox_open",
    "ليبناكل_كريبتو_سيكريتبوكس_افتح_يسي": "libnacl.crypto_secretbox_open_easy",
    "ليبناكل_كريبتو_سيكريتبوكس_يسي": "libnacl.crypto_secretbox_easy",
    "ليبناكل_كريبتو_فيريفي_16": "libnacl.crypto_verify_16",
    "ليبناكل_كريبتو_فيريفي_32": "libnacl.crypto_verify_32",
    "ليبناكل_كريبتو_فيريفي_64": "libnacl.crypto_verify_64",
    "ليبناكل_كريبتو_كدف_ديريف_فروم_مفتاح": "libnacl.crypto_kdf_derive_from_key",
    "ليبناكل_كريبتو_كدف_كيجين": "libnacl.crypto_kdf_keygen",
    "ليبناكل_كريبتو_كس_سيد_كيبير": "libnacl.crypto_kx_seed_keypair",
    "ليبناكل_كريبتو_كس_سيرفير_سيسيون_مفاتيح": "libnacl.crypto_kx_server_session_keys",
    "ليبناكل_كريبتو_كس_كلينت_سيسيون_مفاتيح": "libnacl.crypto_kx_client_session_keys",
    "ليبناكل_كريبتو_كس_كيبير": "libnacl.crypto_kx_keypair",
    "ليبناكل_كريبتو_هاش": "libnacl.crypto_hash",
    "ليبناكل_كريبتو_هاش_شا_256": "libnacl.crypto_hash_sha256",
    "ليبناكل_كريبتو_هاش_شا_512": "libnacl.crypto_hash_sha512",
    "ليبناكل_كريبتو_ونيتيميوث": "libnacl.crypto_onetimeauth",
    "ليبناكل_كريبتو_ونيتيميوث_بريميتيف": "libnacl.crypto_onetimeauth_primitive",
    "ليبناكل_كريبتو_ونيتيميوث_فيريفي": "libnacl.crypto_onetimeauth_verify",
    "ليبناكل_كس_يكستشانج_مفتاح": "libnacl.kx.ExchangeKey",
    "ليبناكل_كس_يكستشانج_مفتاح_جلب_ايسجكم": "libnacl.kx.ExchangeKey.get_aesgcm",
    "ليبناكل_كس_يكستشانج_مفتاح_جلب_تشاتشا": "libnacl.kx.ExchangeKey.get_chacha",
    "ليبناكل_كس_يكستشانج_مفتاح_جلب_كريبت": "libnacl.kx.ExchangeKey.get_crypt",
    "ليبناكل_كس_يكستشانج_مفتاح_جلب_كستشاتشا": "libnacl.kx.ExchangeKey.get_xchacha",
    "ليبناكل_كس_يكستشانج_مفتاح_ديكريبت_سيرفير": "libnacl.kx.ExchangeKey.decrypt_server",
    "ليبناكل_كس_يكستشانج_مفتاح_ديكريبت_كلينت": "libnacl.kx.ExchangeKey.decrypt_client",
    "ليبناكل_كس_يكستشانج_مفتاح_سيرفير_سيسيون_مفاتيح": "libnacl.kx.ExchangeKey.server_session_keys",
    "ليبناكل_كس_يكستشانج_مفتاح_كلينت_سيسيون_مفاتيح": "libnacl.kx.ExchangeKey.client_session_keys",
    "ليبناكل_كس_يكستشانج_مفتاح_ينكريبت_سيرفير": "libnacl.kx.ExchangeKey.encrypt_server",
    "ليبناكل_كس_يكستشانج_مفتاح_ينكريبت_كلينت": "libnacl.kx.ExchangeKey.encrypt_client",
    "ليبناكل_وتيلس_ايد_مفتاح": "libnacl.utils.aead_key",
    "ليبناكل_وتيلس_حمّل_مفتاح": "libnacl.utils.load_key",
    "ليبناكل_وتيلس_راند_ايد_كستشاتشا_نونك": "libnacl.utils.rand_aead_xchacha_nonce",
    "ليبناكل_وتيلس_راند_ايد_نونك": "libnacl.utils.rand_aead_nonce",
    "ليبناكل_وتيلس_راند_نونك": "libnacl.utils.rand_nonce",
    "ليبناكل_وتيلس_سالسا_مفتاح": "libnacl.utils.salsa_key",
    "ليبناكل_وتيلس_وقت_نونك": "libnacl.utils.time_nonce",
    "ليبناكل_ينكود_أساس_16_ديكود": "libnacl.encode.base16_decode",
    "ليبناكل_ينكود_أساس_16_ينكود": "libnacl.encode.base16_encode",
    "ليبناكل_ينكود_أساس_32_ديكود": "libnacl.encode.base32_decode",
    "ليبناكل_ينكود_أساس_32_ينكود": "libnacl.encode.base32_encode",
    "ليبناكل_ينكود_أساس_64_ديكود": "libnacl.encode.base64_decode",
    "ليبناكل_ينكود_أساس_64_ينكود": "libnacl.encode.base64_encode",
    "ليبناكل_ينكود_هيكس_ديكود": "libnacl.encode.hex_decode",
    "ليبناكل_ينكود_هيكس_ينكود": "libnacl.encode.hex_encode",
}

LIBNACL_CONSTS = {
    "ليبناكل_DOC_RUN": "libnacl.DOC_RUN",
    "ليبناكل_HAS_AEAD": "libnacl.HAS_AEAD",
    "ليبناكل_HAS_AEAD_ايس256جكم": "libnacl.HAS_AEAD_AES256GCM",
    "ليبناكل_HAS_AEAD_تشاتشا20بولي1305_IETF": "libnacl.HAS_AEAD_CHACHA20POLY1305_IETF",
    "ليبناكل_HAS_AEAD_كستشاتشا20بولي1305_IETF": "libnacl.HAS_AEAD_XCHACHA20POLY1305_IETF",
    "ليبناكل_HAS_CRYPT_KDF": "libnacl.HAS_CRYPT_KDF",
    "ليبناكل_HAS_CRYPT_KX": "libnacl.HAS_CRYPT_KX",
    "ليبناكل_HAS_RAND_SEED": "libnacl.HAS_RAND_SEED",
    "ليبناكل_HAS_SEAL": "libnacl.HAS_SEAL",
}

IMPORT_MODULES = ['libnacl', 'libnacl.aead', 'libnacl.base', 'libnacl.blake', 'libnacl.dual', 'libnacl.encode', 'libnacl.kx', 'libnacl.public', 'libnacl.sealed', 'libnacl.secret', 'libnacl.secret_easy', 'libnacl.sign', 'libnacl.utils']
IMPORT_CHECK = r"(?<![\w.])(?:libnacl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBNACL_HELP = [
    "# libnacl - مكتبة libnacl للغة APL",
]

_LIBNACL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libnacl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBNACL_CONSTS:
        return LIBNACL_CONSTS[word]
    if word in LIBNACL_FUNCS:
        return LIBNACL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBNACL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBNACL_TOKEN.sub(_libnacl_replace, text)
