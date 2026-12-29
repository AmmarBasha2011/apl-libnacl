Last updated: 2026-12-06

# مكتبة libnacl للغة APL

مكتبة libnacl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `libnacl`.

## التثبيت

```
عمار مكتبة تحميل libnacl
```

أو من داخل مشروعك:

```apl
استورد libnacl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `libnacl`، فلازم تكون متسطبة:

```
pip install libnacl
```

## الكلمات اللي بتضيفها

**146 عنصراً عربياً** (الدوال: 137، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليبناكل_أساس_أساس_مفتاح` | `libnacl.base.BaseKey` | دالة |
| `ليبناكل_أساس_أساس_مفتاح_ساف` | `libnacl.base.BaseKey.save` | دالة |
| `ليبناكل_أساس_أساس_مفتاح_فور_جسون` | `libnacl.base.BaseKey.for_json` | دالة |
| `ليبناكل_أساس_أساس_مفتاح_هيكس_بك` | `libnacl.base.BaseKey.hex_pk` | دالة |
| `ليبناكل_أساس_أساس_مفتاح_هيكس_سك` | `libnacl.base.BaseKey.hex_sk` | دالة |
| `ليبناكل_أساس_أساس_مفتاح_هيكس_سيد` | `libnacl.base.BaseKey.hex_seed` | دالة |
| `ليبناكل_أساس_أساس_مفتاح_هيكس_فك` | `libnacl.base.BaseKey.hex_vk` | دالة |
| `ليبناكل_أساس_أساس_مفتاح_هيكس_كس_بك` | `libnacl.base.BaseKey.hex_kx_pk` | دالة |
| `ليبناكل_أساس_أساس_مفتاح_هيكس_كس_سك` | `libnacl.base.BaseKey.hex_kx_sk` | دالة |
| `ليبناكل_ايد_AEAD` | `libnacl.aead.AEAD` | دالة |
| `ليبناكل_ايد_AEAD_ايسجكم` | `libnacl.aead.AEAD_AESGCM` | دالة |
| `ليبناكل_ايد_AEAD_تشاتشا` | `libnacl.aead.AEAD_CHACHA` | دالة |
| `ليبناكل_ايد_AEAD_ديكريبت` | `libnacl.aead.AEAD.decrypt` | دالة |
| `ليبناكل_ايد_AEAD_ديكريبت_ونباكيد` | `libnacl.aead.AEAD.decrypt_unpacked` | دالة |
| `ليبناكل_ايد_AEAD_كستشاتشا` | `libnacl.aead.AEAD_XCHACHA` | دالة |
| `ليبناكل_ايد_AEAD_وس_ايسجكم` | `libnacl.aead.AEAD.useAESGCM` | دالة |
| `ليبناكل_ايد_AEAD_وس_كستشاتشا` | `libnacl.aead.AEAD.useXCHACHA` | دالة |
| `ليبناكل_ايد_AEAD_ينكريبت` | `libnacl.aead.AEAD.encrypt` | دالة |
| `ليبناكل_بايتات_يق` | `libnacl.bytes_eq` | دالة |
| `ليبناكل_بلاك_بلاك_2_ب` | `libnacl.blake.Blake2b` | دالة |
| `ليبناكل_بلاك_بلاك_2_ب_2` | `libnacl.blake.blake2b` | دالة |
| `ليبناكل_بلاك_بلاك_2_ب_ديجيست` | `libnacl.blake.Blake2b.digest` | دالة |
| `ليبناكل_بلاك_بلاك_2_ب_هيكسديجيست` | `libnacl.blake.Blake2b.hexdigest` | دالة |
| `ليبناكل_بوبليك_بوبليك_مفتاح` | `libnacl.public.PublicKey` | دالة |
| `ليبناكل_بوبليك_بوكس` | `libnacl.public.Box` | دالة |
| `ليبناكل_بوبليك_بوكس_ديكريبت` | `libnacl.public.Box.decrypt` | دالة |
| `ليبناكل_بوبليك_بوكس_ينكريبت` | `libnacl.public.Box.encrypt` | دالة |
| `ليبناكل_بوبليك_سيكريت_مفتاح` | `libnacl.public.SecretKey` | دالة |
| `ليبناكل_دوال_دوال_سيكريت` | `libnacl.dual.DualSecret` | دالة |
| `ليبناكل_دوال_دوال_سيكريت_سيجن` | `libnacl.dual.DualSecret.sign` | دالة |
| `ليبناكل_دوال_دوال_سيكريت_سيجناتور` | `libnacl.dual.DualSecret.signature` | دالة |
| `ليبناكل_راندومبيتيس` | `libnacl.randombytes` | دالة |
| `ليبناكل_راندومبيتيس_أغلق` | `libnacl.randombytes_close` | دالة |
| `ليبناكل_راندومبيتيس_بوف` | `libnacl.randombytes_buf` | دالة |
| `ليبناكل_راندومبيتيس_بوف_ديتيرمينيستيك` | `libnacl.randombytes_buf_deterministic` | دالة |
| `ليبناكل_راندومبيتيس_ستير` | `libnacl.randombytes_stir` | دالة |
| `ليبناكل_راندومبيتيس_عشوائي` | `libnacl.randombytes_random` | دالة |
| `ليبناكل_راندومبيتيس_ونيفورم` | `libnacl.randombytes_uniform` | دالة |
| `ليبناكل_سوديوم_فيرسيون_نص` | `libnacl.sodium_version_string` | دالة |
| `ليبناكل_سوديوم_ليبراري_فيرسيون_ماجور` | `libnacl.sodium_library_version_major` | دالة |
| `ليبناكل_سوديوم_ليبراري_فيرسيون_مينور` | `libnacl.sodium_library_version_minor` | دالة |
| `ليبناكل_سيجن_سيجنير` | `libnacl.sign.Signer` | دالة |
| `ليبناكل_سيجن_سيجنير_سيجن` | `libnacl.sign.Signer.sign` | دالة |
| `ليبناكل_سيجن_سيجنير_سيجناتور` | `libnacl.sign.Signer.signature` | دالة |
| `ليبناكل_سيجن_فيريفير` | `libnacl.sign.Verifier` | دالة |
| `ليبناكل_سيجن_فيريفير_فيريفي` | `libnacl.sign.Verifier.verify` | دالة |
| `ليبناكل_سيكريت_سيكريت_بوكس` | `libnacl.secret.SecretBox` | دالة |
| `ليبناكل_سيكريت_سيكريت_بوكس_ديكريبت` | `libnacl.secret.SecretBox.decrypt` | دالة |
| `ليبناكل_سيكريت_سيكريت_بوكس_ينكريبت` | `libnacl.secret.SecretBox.encrypt` | دالة |
| `ليبناكل_سيكريت_يسي_سيكريت_بوكس_يسي` | `libnacl.secret_easy.SecretBoxEasy` | دالة |
| `ليبناكل_سيكريت_يسي_سيكريت_بوكس_يسي_ديكريبت` | `libnacl.secret_easy.SecretBoxEasy.decrypt` | دالة |
| `ليبناكل_سيكريت_يسي_سيكريت_بوكس_يسي_ينكريبت` | `libnacl.secret_easy.SecretBoxEasy.encrypt` | دالة |
| `ليبناكل_سيليد_سيليد_بوكس` | `libnacl.sealed.SealedBox` | دالة |
| `ليبناكل_سيليد_سيليد_بوكس_ديكريبت` | `libnacl.sealed.SealedBox.decrypt` | دالة |
| `ليبناكل_سيليد_سيليد_بوكس_ينكريبت` | `libnacl.sealed.SealedBox.encrypt` | دالة |
| `ليبناكل_كريبت_خطأ` | `libnacl.CryptError` | دالة |
| `ليبناكل_كريبتو_اوث` | `libnacl.crypto_auth` | دالة |
| `ليبناكل_كريبتو_اوث_فيريفي` | `libnacl.crypto_auth_verify` | دالة |
| `ليبناكل_كريبتو_ايد_ايس_256_جكم_ديكريبت` | `libnacl.crypto_aead_aes256gcm_decrypt` | دالة |
| `ليبناكل_كريبتو_ايد_ايس_256_جكم_ينكريبت` | `libnacl.crypto_aead_aes256gcm_encrypt` | دالة |
| `ليبناكل_كريبتو_ايد_تشاتشا_20_بولي_1305_يتف_ديكريبت` | `libnacl.crypto_aead_chacha20poly1305_ietf_decrypt` | دالة |
| `ليبناكل_كريبتو_ايد_تشاتشا_20_بولي_1305_يتف_ينكريبت` | `libnacl.crypto_aead_chacha20poly1305_ietf_encrypt` | دالة |
| `ليبناكل_كريبتو_ايد_كستشاتشا_20_بولي_1305_يتف_ديكريبت` | `libnacl.crypto_aead_xchacha20poly1305_ietf_decrypt` | دالة |
| `ليبناكل_كريبتو_ايد_كستشاتشا_20_بولي_1305_يتف_ينكريبت` | `libnacl.crypto_aead_xchacha20poly1305_ietf_encrypt` | دالة |
| `ليبناكل_كريبتو_بوكس` | `libnacl.crypto_box` | دالة |
| `ليبناكل_كريبتو_بوكس_افتح` | `libnacl.crypto_box_open` | دالة |
| `ليبناكل_كريبتو_بوكس_افتح_افتيرنم` | `libnacl.crypto_box_open_afternm` | دالة |
| `ليبناكل_كريبتو_بوكس_افتح_يسي` | `libnacl.crypto_box_open_easy` | دالة |
| `ليبناكل_كريبتو_بوكس_افتح_يسي_افتيرنم` | `libnacl.crypto_box_open_easy_afternm` | دالة |
| `ليبناكل_كريبتو_بوكس_افتيرنم` | `libnacl.crypto_box_afternm` | دالة |
| `ليبناكل_كريبتو_بوكس_بيفورينم` | `libnacl.crypto_box_beforenm` | دالة |
| `ليبناكل_كريبتو_بوكس_سيد_كيبير` | `libnacl.crypto_box_seed_keypair` | دالة |
| `ليبناكل_كريبتو_بوكس_سيل` | `libnacl.crypto_box_seal` | دالة |
| `ليبناكل_كريبتو_بوكس_سيل_افتح` | `libnacl.crypto_box_seal_open` | دالة |
| `ليبناكل_كريبتو_بوكس_كيبير` | `libnacl.crypto_box_keypair` | دالة |
| `ليبناكل_كريبتو_بوكس_يسي` | `libnacl.crypto_box_easy` | دالة |
| `ليبناكل_كريبتو_بوكس_يسي_افتيرنم` | `libnacl.crypto_box_easy_afternm` | دالة |
| `ليبناكل_كريبتو_تدفق` | `libnacl.crypto_stream` | دالة |
| `ليبناكل_كريبتو_تدفق_كسور` | `libnacl.crypto_stream_xor` | دالة |
| `ليبناكل_كريبتو_جينيريتشاش` | `libnacl.crypto_generichash` | دالة |
| `ليبناكل_كريبتو_سكالارمولت_أساس` | `libnacl.crypto_scalarmult_base` | دالة |
| `ليبناكل_كريبتو_سيجن` | `libnacl.crypto_sign` | دالة |
| `ليبناكل_كريبتو_سيجن_افتح` | `libnacl.crypto_sign_open` | دالة |
| `ليبناكل_كريبتو_سيجن_ديتاتشيد` | `libnacl.crypto_sign_detached` | دالة |
| `ليبناكل_كريبتو_سيجن_سيد_كيبير` | `libnacl.crypto_sign_seed_keypair` | دالة |
| `ليبناكل_كريبتو_سيجن_فيريفي_ديتاتشيد` | `libnacl.crypto_sign_verify_detached` | دالة |
| `ليبناكل_كريبتو_سيجن_كيبير` | `libnacl.crypto_sign_keypair` | دالة |
| `ليبناكل_كريبتو_سيجن_يد_25519_بك_إلى_كورف_25519` | `libnacl.crypto_sign_ed25519_pk_to_curve25519` | دالة |
| `ليبناكل_كريبتو_سيجن_يد_25519_سك_إلى_بك` | `libnacl.crypto_sign_ed25519_sk_to_pk` | دالة |
| `ليبناكل_كريبتو_سيجن_يد_25519_سك_إلى_سيد` | `libnacl.crypto_sign_ed25519_sk_to_seed` | دالة |
| `ليبناكل_كريبتو_سيجن_يد_25519_سك_إلى_كورف_25519` | `libnacl.crypto_sign_ed25519_sk_to_curve25519` | دالة |
| `ليبناكل_كريبتو_سيجن_يد_25519_كيبير` | `libnacl.crypto_sign_ed25519_keypair` | دالة |
| `ليبناكل_كريبتو_سيكريتبوكس` | `libnacl.crypto_secretbox` | دالة |
| `ليبناكل_كريبتو_سيكريتبوكس_افتح` | `libnacl.crypto_secretbox_open` | دالة |
| `ليبناكل_كريبتو_سيكريتبوكس_افتح_يسي` | `libnacl.crypto_secretbox_open_easy` | دالة |
| `ليبناكل_كريبتو_سيكريتبوكس_يسي` | `libnacl.crypto_secretbox_easy` | دالة |
| `ليبناكل_كريبتو_فيريفي_16` | `libnacl.crypto_verify_16` | دالة |
| `ليبناكل_كريبتو_فيريفي_32` | `libnacl.crypto_verify_32` | دالة |
| `ليبناكل_كريبتو_فيريفي_64` | `libnacl.crypto_verify_64` | دالة |
| `ليبناكل_كريبتو_كدف_ديريف_فروم_مفتاح` | `libnacl.crypto_kdf_derive_from_key` | دالة |
| `ليبناكل_كريبتو_كدف_كيجين` | `libnacl.crypto_kdf_keygen` | دالة |
| `ليبناكل_كريبتو_كس_سيد_كيبير` | `libnacl.crypto_kx_seed_keypair` | دالة |
| `ليبناكل_كريبتو_كس_سيرفير_سيسيون_مفاتيح` | `libnacl.crypto_kx_server_session_keys` | دالة |
| `ليبناكل_كريبتو_كس_كلينت_سيسيون_مفاتيح` | `libnacl.crypto_kx_client_session_keys` | دالة |
| `ليبناكل_كريبتو_كس_كيبير` | `libnacl.crypto_kx_keypair` | دالة |
| `ليبناكل_كريبتو_هاش` | `libnacl.crypto_hash` | دالة |
| `ليبناكل_كريبتو_هاش_شا_256` | `libnacl.crypto_hash_sha256` | دالة |
| `ليبناكل_كريبتو_هاش_شا_512` | `libnacl.crypto_hash_sha512` | دالة |
| `ليبناكل_كريبتو_ونيتيميوث` | `libnacl.crypto_onetimeauth` | دالة |
| `ليبناكل_كريبتو_ونيتيميوث_بريميتيف` | `libnacl.crypto_onetimeauth_primitive` | دالة |
| `ليبناكل_كريبتو_ونيتيميوث_فيريفي` | `libnacl.crypto_onetimeauth_verify` | دالة |
| `ليبناكل_كس_يكستشانج_مفتاح` | `libnacl.kx.ExchangeKey` | دالة |
| `ليبناكل_كس_يكستشانج_مفتاح_جلب_ايسجكم` | `libnacl.kx.ExchangeKey.get_aesgcm` | دالة |
| `ليبناكل_كس_يكستشانج_مفتاح_جلب_تشاتشا` | `libnacl.kx.ExchangeKey.get_chacha` | دالة |
| `ليبناكل_كس_يكستشانج_مفتاح_جلب_كريبت` | `libnacl.kx.ExchangeKey.get_crypt` | دالة |
| `ليبناكل_كس_يكستشانج_مفتاح_جلب_كستشاتشا` | `libnacl.kx.ExchangeKey.get_xchacha` | دالة |
| `ليبناكل_كس_يكستشانج_مفتاح_ديكريبت_سيرفير` | `libnacl.kx.ExchangeKey.decrypt_server` | دالة |
| `ليبناكل_كس_يكستشانج_مفتاح_ديكريبت_كلينت` | `libnacl.kx.ExchangeKey.decrypt_client` | دالة |
| `ليبناكل_كس_يكستشانج_مفتاح_سيرفير_سيسيون_مفاتيح` | `libnacl.kx.ExchangeKey.server_session_keys` | دالة |
| `ليبناكل_كس_يكستشانج_مفتاح_كلينت_سيسيون_مفاتيح` | `libnacl.kx.ExchangeKey.client_session_keys` | دالة |
| `ليبناكل_كس_يكستشانج_مفتاح_ينكريبت_سيرفير` | `libnacl.kx.ExchangeKey.encrypt_server` | دالة |
| `ليبناكل_كس_يكستشانج_مفتاح_ينكريبت_كلينت` | `libnacl.kx.ExchangeKey.encrypt_client` | دالة |
| `ليبناكل_وتيلس_ايد_مفتاح` | `libnacl.utils.aead_key` | دالة |
| `ليبناكل_وتيلس_حمّل_مفتاح` | `libnacl.utils.load_key` | دالة |
| `ليبناكل_وتيلس_راند_ايد_كستشاتشا_نونك` | `libnacl.utils.rand_aead_xchacha_nonce` | دالة |
| `ليبناكل_وتيلس_راند_ايد_نونك` | `libnacl.utils.rand_aead_nonce` | دالة |
| `ليبناكل_وتيلس_راند_نونك` | `libnacl.utils.rand_nonce` | دالة |
| `ليبناكل_وتيلس_سالسا_مفتاح` | `libnacl.utils.salsa_key` | دالة |
| `ليبناكل_وتيلس_وقت_نونك` | `libnacl.utils.time_nonce` | دالة |
| `ليبناكل_ينكود_أساس_16_ديكود` | `libnacl.encode.base16_decode` | دالة |
| `ليبناكل_ينكود_أساس_16_ينكود` | `libnacl.encode.base16_encode` | دالة |
| `ليبناكل_ينكود_أساس_32_ديكود` | `libnacl.encode.base32_decode` | دالة |
| `ليبناكل_ينكود_أساس_32_ينكود` | `libnacl.encode.base32_encode` | دالة |
| `ليبناكل_ينكود_أساس_64_ديكود` | `libnacl.encode.base64_decode` | دالة |
| `ليبناكل_ينكود_أساس_64_ينكود` | `libnacl.encode.base64_encode` | دالة |
| `ليبناكل_ينكود_هيكس_ديكود` | `libnacl.encode.hex_decode` | دالة |
| `ليبناكل_ينكود_هيكس_ينكود` | `libnacl.encode.hex_encode` | دالة |
| `ليبناكل_DOC_RUN` | `libnacl.DOC_RUN` | ثابت |
| `ليبناكل_HAS_AEAD` | `libnacl.HAS_AEAD` | ثابت |
| `ليبناكل_HAS_AEAD_ايس256جكم` | `libnacl.HAS_AEAD_AES256GCM` | ثابت |
| `ليبناكل_HAS_AEAD_تشاتشا20بولي1305_IETF` | `libnacl.HAS_AEAD_CHACHA20POLY1305_IETF` | ثابت |
| `ليبناكل_HAS_AEAD_كستشاتشا20بولي1305_IETF` | `libnacl.HAS_AEAD_XCHACHA20POLY1305_IETF` | ثابت |
| `ليبناكل_HAS_CRYPT_KDF` | `libnacl.HAS_CRYPT_KDF` | ثابت |
| `ليبناكل_HAS_CRYPT_KX` | `libnacl.HAS_CRYPT_KX` | ثابت |
| `ليبناكل_HAS_RAND_SEED` | `libnacl.HAS_RAND_SEED` | ثابت |
| `ليبناكل_HAS_SEAL` | `libnacl.HAS_SEAL` | ثابت |
