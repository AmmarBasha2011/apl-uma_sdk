Last updated: 2026-12-07

# مكتبة uma_sdk للغة APL

مكتبة uma للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `uma`.

## التثبيت

```
عمار مكتبة تحميل uma_sdk
```

أو من داخل مشروعك:

```apl
استورد uma
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `uma`، فلازم تكون متسطبة:

```
pip install uma-sdk
```

## الكلمات اللي بتضيفها

**170 عنصراً عربياً** (الدوال: 160، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وما_JSO_نابل_JSO_نابل` | `uma.JSONable.JSONable` | دالة |
| `وما_JSO_نابل_JSO_نابل_إلى_جسون` | `uma.JSONable.JSONable.to_json` | دالة |
| `وما_JSO_نابل_JSO_نابل_إلى_قاموس` | `uma.JSONable.JSONable.to_dict` | دالة |
| `وما_JSO_نابل_JSO_نابل_فروم_جسون` | `uma.JSONable.JSONable.from_json` | دالة |
| `وما_بروتوكول_باكينج_سيجناتور_باكينج_سيجناتور` | `uma.protocol.backing_signature.BackingSignature` | دالة |
| `وما_بروتوكول_بوبكي_ريسبونس_بوبكي_ريسبونس` | `uma.protocol.pubkey_response.PubkeyResponse` | دالة |
| `وما_بروتوكول_بوبكي_ريسبونس_بوبكي_ريسبونس_إلى_قاموس` | `uma.protocol.pubkey_response.PubkeyResponse.to_dict` | دالة |
| `وما_بروتوكول_بوبكي_ريسبونس_بوبكي_ريسبونس_جلب_سيجنينج_بوبكي` | `uma.protocol.pubkey_response.PubkeyResponse.get_signing_pubkey` | دالة |
| `وما_بروتوكول_بوبكي_ريسبونس_بوبكي_ريسبونس_جلب_ينكريبتيون_بوبكي` | `uma.protocol.pubkey_response.PubkeyResponse.get_encryption_pubkey` | دالة |
| `وما_بروتوكول_بوست_تكس_رد_نداء_بوست_ترانساكتيون_رد_نداء` | `uma.protocol.post_tx_callback.PostTransactionCallback` | دالة |
| `وما_بروتوكول_بوست_تكس_رد_نداء_بوست_ترانساكتيون_رد_نداء_سيجنابل_بيلود` | `uma.protocol.post_tx_callback.PostTransactionCallback.signable_payload` | دالة |
| `وما_بروتوكول_بوست_تكس_رد_نداء_ترانساكتيون_ستاتوس` | `uma.protocol.post_tx_callback.TransactionStatus` | دالة |
| `وما_بروتوكول_بوست_تكس_رد_نداء_وتكسو_ويث_اماونت` | `uma.protocol.post_tx_callback.UtxoWithAmount` | دالة |
| `وما_بروتوكول_بير_بيانات_إنشاء_بير_بيانات` | `uma.protocol.payer_data.create_payer_data` | دالة |
| `وما_بروتوكول_بير_بيانات_كومبليانك_بير_بيانات` | `uma.protocol.payer_data.CompliancePayerData` | دالة |
| `وما_بروتوكول_بير_بيانات_كومبليانك_فروم_بير_بيانات` | `uma.protocol.payer_data.compliance_from_payer_data` | دالة |
| `وما_بروتوكول_بيريق_بي_ريكويست` | `uma.protocol.payreq.PayRequest` | دالة |
| `وما_بروتوكول_بيريق_بي_ريكويست_ألحق_باكينج_سيجناتور` | `uma.protocol.payreq.PayRequest.append_backing_signature` | دالة |
| `وما_بروتوكول_بيريق_بي_ريكويست_إلى_ريكويست_بارامس` | `uma.protocol.payreq.PayRequest.to_request_params` | دالة |
| `وما_بروتوكول_بيريق_بي_ريكويست_إلى_قاموس` | `uma.protocol.payreq.PayRequest.to_dict` | دالة |
| `وما_بروتوكول_بيريق_بي_ريكويست_سيجنابل_بيلود` | `uma.protocol.payreq.PayRequest.signable_payload` | دالة |
| `وما_بروتوكول_بيريق_بي_ريكويست_فروم_جسون` | `uma.protocol.payreq.PayRequest.from_json` | دالة |
| `وما_بروتوكول_بيريق_بي_ريكويست_فروم_ريكويست_بارامس` | `uma.protocol.payreq.PayRequest.from_request_params` | دالة |
| `وما_بروتوكول_بيريق_بي_ريكويست_هل_وما_ريكويست` | `uma.protocol.payreq.PayRequest.is_uma_request` | دالة |
| `وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس` | `uma.protocol.payreq_response.PayReqResponse` | دالة |
| `وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_ألحق_باكينج_سيجناتور` | `uma.protocol.payreq_response.PayReqResponse.append_backing_signature` | دالة |
| `وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_إلى_قاموس` | `uma.protocol.payreq_response.PayReqResponse.to_dict` | دالة |
| `وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_بيمينت_معلومات` | `uma.protocol.payreq_response.PayReqResponsePaymentInfo` | دالة |
| `وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_بيمينت_معلومات_إلى_قاموس` | `uma.protocol.payreq_response.PayReqResponsePaymentInfo.to_dict` | دالة |
| `وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_جلب_كومبليانك` | `uma.protocol.payreq_response.PayReqResponse.get_compliance` | دالة |
| `وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_كومبليانك` | `uma.protocol.payreq_response.PayReqResponseCompliance` | دالة |
| `وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_كومبليانك_سيجنابل_بيلود` | `uma.protocol.payreq_response.PayReqResponseCompliance.signable_payload` | دالة |
| `وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_كومبليانك_فروم_بي_بيانات` | `uma.protocol.payreq_response.PayReqResponseCompliance.from_payee_data` | دالة |
| `وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_هل_وما_ريسبونس` | `uma.protocol.payreq_response.PayReqResponse.is_uma_response` | دالة |
| `وما_بروتوكول_سيتليمينت_سيتليمينت_اسيت` | `uma.protocol.settlement.SettlementAsset` | دالة |
| `وما_بروتوكول_سيتليمينت_سيتليمينت_خيار` | `uma.protocol.settlement.SettlementOption` | دالة |
| `وما_بروتوكول_سيتليمينت_سيتليمينت_معلومات` | `uma.protocol.settlement.SettlementInfo` | دالة |
| `وما_بروتوكول_ف_0_بيريق_بي_ريكويست` | `uma.protocol.v0.payreq.PayRequest` | دالة |
| `وما_بروتوكول_ف_0_كورينسي_كورينسي` | `uma.protocol.v0.currency.Currency` | دالة |
| `وما_بروتوكول_ف_1_بيريق_بي_ريكويست` | `uma.protocol.v1.payreq.PayRequest` | دالة |
| `وما_بروتوكول_ف_1_بيريق_بي_ريكويست_إلى_قاموس` | `uma.protocol.v1.payreq.PayRequest.to_dict` | دالة |
| `وما_بروتوكول_ف_1_كورينسي_كورينسي` | `uma.protocol.v1.currency.Currency` | دالة |
| `وما_بروتوكول_ف_1_كورينسي_كورينسي_إلى_قاموس` | `uma.protocol.v1.currency.Currency.to_dict` | دالة |
| `وما_بروتوكول_كاونتيربارتي_بيانات_إنشاء_كاونتيربارتي_بيانات_خيارات` | `uma.protocol.counterparty_data.create_counterparty_data_options` | دالة |
| `وما_بروتوكول_كاونتيربارتي_بيانات_كاونتيربارتي_بيانات_خيار` | `uma.protocol.counterparty_data.CounterpartyDataOption` | دالة |
| `وما_بروتوكول_كاونتيربارتي_بيانات_كاونتيربارتي_بيانات_مفاتيح` | `uma.protocol.counterparty_data.CounterpartyDataKeys` | دالة |
| `وما_بروتوكول_كورينسي_كورينسي` | `uma.protocol.currency.Currency` | دالة |
| `وما_بروتوكول_كورينسي_كورينسي_إلى_قاموس` | `uma.protocol.currency.Currency.to_dict` | دالة |
| `وما_بروتوكول_كورينسي_كورينسي_فروم_جسون` | `uma.protocol.currency.Currency.from_json` | دالة |
| `وما_بروتوكول_كيك_ستاتوس_كيك_ستاتوس` | `uma.protocol.kyc_status.KycStatus` | دالة |
| `وما_بروتوكول_كيك_ستاتوس_كيك_ستاتوس_إلى_بايتات` | `uma.protocol.kyc_status.KycStatus.to_bytes` | دالة |
| `وما_بروتوكول_كيك_ستاتوس_كيك_ستاتوس_فروم_بايتات` | `uma.protocol.kyc_status.KycStatus.from_bytes` | دالة |
| `وما_بروتوكول_لنورلب_ريسبونس_لنورل_كومبليانك_ريسبونس` | `uma.protocol.lnurlp_response.LnurlComplianceResponse` | دالة |
| `وما_بروتوكول_لنورلب_ريسبونس_لنورلب_ريسبونس` | `uma.protocol.lnurlp_response.LnurlpResponse` | دالة |
| `وما_بروتوكول_لنورلب_ريسبونس_لنورلب_ريسبونس_ألحق_باكينج_سيجناتور` | `uma.protocol.lnurlp_response.LnurlpResponse.append_backing_signature` | دالة |
| `وما_بروتوكول_لنورلب_ريسبونس_لنورلب_ريسبونس_سيجنابل_بيلود` | `uma.protocol.lnurlp_response.LnurlpResponse.signable_payload` | دالة |
| `وما_بروتوكول_لنورلب_ريسبونس_لنورلب_ريسبونس_هل_وما_ريسبونس` | `uma.protocol.lnurlp_response.LnurlpResponse.is_uma_response` | دالة |
| `وما_بروتوكول_لنورلب_ريكويست_لنورلب_ريكويست` | `uma.protocol.lnurlp_request.LnurlpRequest` | دالة |
| `وما_بروتوكول_لنورلب_ريكويست_لنورلب_ريكويست_ألحق_باكينج_سيجناتور` | `uma.protocol.lnurlp_request.LnurlpRequest.append_backing_signature` | دالة |
| `وما_بروتوكول_لنورلب_ريكويست_لنورلب_ريكويست_سيجنابل_بيلود` | `uma.protocol.lnurlp_request.LnurlpRequest.signable_payload` | دالة |
| `وما_بروتوكول_لنورلب_ريكويست_لنورلب_ريكويست_هل_وما_ريكويست` | `uma.protocol.lnurlp_request.LnurlpRequest.is_uma_request` | دالة |
| `وما_بروتوكول_لنورلب_ريكويست_لنورلب_ريكويست_ينكود_إلى_ورل` | `uma.protocol.lnurlp_request.LnurlpRequest.encode_to_url` | دالة |
| `وما_بروتوكول_ينفويك_ينفويك` | `uma.protocol.invoice.Invoice` | دالة |
| `وما_بروتوكول_ينفويك_ينفويك_إلى_بيتش_32_نص` | `uma.protocol.invoice.Invoice.to_bech32_string` | دالة |
| `وما_بروتوكول_ينفويك_ينفويك_تلف_طبّق` | `uma.protocol.invoice.Invoice.tlv_map` | دالة |
| `وما_بروتوكول_ينفويك_ينفويك_فروم_بيتش_32_نص` | `uma.protocol.invoice.Invoice.from_bech32_string` | دالة |
| `وما_بروتوكول_ينفويك_ينفويك_كاونتيربارتي_بيانات_خيارات` | `uma.protocol.invoice.InvoiceCounterpartyDataOptions` | دالة |
| `وما_بروتوكول_ينفويك_ينفويك_كاونتيربارتي_بيانات_خيارات_إلى_بايتات` | `uma.protocol.invoice.InvoiceCounterpartyDataOptions.to_bytes` | دالة |
| `وما_بروتوكول_ينفويك_ينفويك_كاونتيربارتي_بيانات_خيارات_فروم_بايتات` | `uma.protocol.invoice.InvoiceCounterpartyDataOptions.from_bytes` | دالة |
| `وما_بروتوكول_ينفويك_ينفويك_كورينسي` | `uma.protocol.invoice.InvoiceCurrency` | دالة |
| `وما_بروتوكول_ينفويك_ينفويك_كورينسي_تلف_طبّق` | `uma.protocol.invoice.InvoiceCurrency.tlv_map` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_اسينك_بوبليك_مفتاح_ذاكرة_مؤقتة` | `uma.public_key_cache.IAsyncPublicKeyCache` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_اسينك_بوبليك_مفتاح_ذاكرة_مؤقتة_جين_أضف_بوبليك_مفتاح_فور_فاسب` | `uma.public_key_cache.IAsyncPublicKeyCache.gen_add_public_key_for_vasp` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_اسينك_بوبليك_مفتاح_ذاكرة_مؤقتة_جين_احذف_بوبليك_مفتاح_فور_فاسب` | `uma.public_key_cache.IAsyncPublicKeyCache.gen_remove_public_key_for_vasp` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_اسينك_بوبليك_مفتاح_ذاكرة_مؤقتة_جين_امسح` | `uma.public_key_cache.IAsyncPublicKeyCache.gen_clear` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_اسينك_بوبليك_مفتاح_ذاكرة_مؤقتة_جين_فيتش_بوبليك_مفتاح_فور_فاسب` | `uma.public_key_cache.IAsyncPublicKeyCache.gen_fetch_public_key_for_vasp` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_بوبليك_مفتاح_ذاكرة_مؤقتة` | `uma.public_key_cache.IPublicKeyCache` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_بوبليك_مفتاح_ذاكرة_مؤقتة_أضف_بوبليك_مفتاح_فور_فاسب` | `uma.public_key_cache.IPublicKeyCache.add_public_key_for_vasp` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_بوبليك_مفتاح_ذاكرة_مؤقتة_احذف_بوبليك_مفتاح_فور_فاسب` | `uma.public_key_cache.IPublicKeyCache.remove_public_key_for_vasp` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_بوبليك_مفتاح_ذاكرة_مؤقتة_امسح` | `uma.public_key_cache.IPublicKeyCache.clear` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_بوبليك_مفتاح_ذاكرة_مؤقتة_فيتش_بوبليك_مفتاح_فور_فاسب` | `uma.public_key_cache.IPublicKeyCache.fetch_public_key_for_vasp` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_ين_ميموري_بوبليك_مفتاح_ذاكرة_مؤقتة` | `uma.public_key_cache.InMemoryPublicKeyCache` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_ين_ميموري_بوبليك_مفتاح_ذاكرة_مؤقتة_أضف_بوبليك_مفتاح_فور_فاسب` | `uma.public_key_cache.InMemoryPublicKeyCache.add_public_key_for_vasp` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_ين_ميموري_بوبليك_مفتاح_ذاكرة_مؤقتة_احذف_بوبليك_مفتاح_فور_فاسب` | `uma.public_key_cache.InMemoryPublicKeyCache.remove_public_key_for_vasp` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_ين_ميموري_بوبليك_مفتاح_ذاكرة_مؤقتة_امسح` | `uma.public_key_cache.InMemoryPublicKeyCache.clear` | دالة |
| `وما_بوبليك_مفتاح_ذاكرة_مؤقتة_ين_ميموري_بوبليك_مفتاح_ذاكرة_مؤقتة_فيتش_بوبليك_مفتاح_فور_فاسب` | `uma.public_key_cache.InMemoryPublicKeyCache.fetch_public_key_for_vasp` | دالة |
| `وما_تلف_وتيلس_TLV_كودابل` | `uma.tlv_utils.TLVCodable` | دالة |
| `وما_تلف_وتيلس_TLV_كودابل_إلى_تلف` | `uma.tlv_utils.TLVCodable.to_tlv` | دالة |
| `وما_تلف_وتيلس_TLV_كودابل_تلف_طبّق` | `uma.tlv_utils.TLVCodable.tlv_map` | دالة |
| `وما_تلف_وتيلس_TLV_كودابل_فروم_تلف` | `uma.tlv_utils.TLVCodable.from_tlv` | دالة |
| `وما_تلف_وتيلس_بيت_كودابل` | `uma.tlv_utils.ByteCodable` | دالة |
| `وما_تلف_وتيلس_بيت_كودابل_إلى_بايتات` | `uma.tlv_utils.ByteCodable.to_bytes` | دالة |
| `وما_تلف_وتيلس_بيت_كودابل_فروم_بايتات` | `uma.tlv_utils.ByteCodable.from_bytes` | دالة |
| `وما_تلف_وتيلس_ونوراب_نوع` | `uma.tlv_utils.unwrap_type` | دالة |
| `وما_جينيراتيد_يرورس_خطأ_ديتيلس` | `uma.generated.errors.ErrorDetails` | دالة |
| `وما_جينيراتيد_يرورس_خطأ_كود` | `uma.generated.errors.ErrorCode` | دالة |
| `وما_سيجنينج_وتيلس_سيجن_بيلود` | `uma.signing_utils.sign_payload` | دالة |
| `وما_سيرت_وتيلس_جلب_بوبكي` | `uma.cert_utils.get_pubkey` | دالة |
| `وما_سيرت_وتيلس_جلب_كس_509_سيرتس` | `uma.cert_utils.get_x509_certs` | دالة |
| `وما_فيرسيون_بارسيد_فيرسيون` | `uma.version.ParsedVersion` | دالة |
| `وما_فيرسيون_بارسيد_فيرسيون_حمّل` | `uma.version.ParsedVersion.load` | دالة |
| `وما_فيرسيون_جلب_سوبورتيد_ماجور_فيرسيونس` | `uma.version.get_supported_major_versions` | دالة |
| `وما_فيرسيون_جلب_سوبورتيد_ماجور_فيرسيونس_فروم_خطأ` | `uma.version.get_supported_major_versions_from_error` | دالة |
| `وما_فيرسيون_جلب_هيغيست_سوبورتيد_فيرسيون_فور_ماجور_فيرسيون` | `uma.version.get_highest_supported_version_for_major_version` | دالة |
| `وما_فيرسيون_سيليكت_لوير_فيرسيون` | `uma.version.select_lower_version` | دالة |
| `وما_فيرسيون_سيليكت_هيغيست_سوبورتيد_فيرسيون` | `uma.version.select_highest_supported_version` | دالة |
| `وما_فيرسيون_هل_فيرسيون_سوبورتيد` | `uma.version.is_version_supported` | دالة |
| `وما_نوع_وتيلس_لاشيء_ثروس` | `uma.type_utils.none_throws` | دالة |
| `وما_نونك_ذاكرة_مؤقتة_I_نونك_ذاكرة_مؤقتة` | `uma.nonce_cache.INonceCache` | دالة |
| `وما_نونك_ذاكرة_مؤقتة_I_نونك_ذاكرة_مؤقتة_بورج_نونسيس_ولدير_ثان` | `uma.nonce_cache.INonceCache.purge_nonces_older_than` | دالة |
| `وما_نونك_ذاكرة_مؤقتة_I_نونك_ذاكرة_مؤقتة_تشيك_اند_ساف_نونك` | `uma.nonce_cache.INonceCache.check_and_save_nonce` | دالة |
| `وما_نونك_ذاكرة_مؤقتة_ين_ميموري_نونك_ذاكرة_مؤقتة` | `uma.nonce_cache.InMemoryNonceCache` | دالة |
| `وما_نونك_ذاكرة_مؤقتة_ين_ميموري_نونك_ذاكرة_مؤقتة_بورج_نونسيس_ولدير_ثان` | `uma.nonce_cache.InMemoryNonceCache.purge_nonces_older_than` | دالة |
| `وما_نونك_ذاكرة_مؤقتة_ين_ميموري_نونك_ذاكرة_مؤقتة_تشيك_اند_ساف_نونك` | `uma.nonce_cache.InMemoryNonceCache.check_and_save_nonce` | دالة |
| `وما_ورلس_هل_دومين_لوكال` | `uma.urls.is_domain_local` | دالة |
| `وما_وما_إنشاء_بوبكي_ريسبونس` | `uma.uma.create_pubkey_response` | دالة |
| `وما_وما_إنشاء_بوست_ترانساكتيون_رد_نداء` | `uma.uma.create_post_transaction_callback` | دالة |
| `وما_وما_إنشاء_بي_ريق_ريسبونس` | `uma.uma.create_pay_req_response` | دالة |
| `وما_وما_إنشاء_بي_ريق_ريسبونس_فور_سيتليمينت_لير` | `uma.uma.create_pay_req_response_for_settlement_layer` | دالة |
| `وما_وما_إنشاء_بي_ريكويست` | `uma.uma.create_pay_request` | دالة |
| `وما_وما_إنشاء_بي_ريكويست_ويث_بير_بيانات` | `uma.uma.create_pay_request_with_payer_data` | دالة |
| `وما_وما_إنشاء_كومبليانك_بير_بيانات` | `uma.uma.create_compliance_payer_data` | دالة |
| `وما_وما_إنشاء_وما_لنورلب_ريسبونس` | `uma.uma.create_uma_lnurlp_response` | دالة |
| `وما_وما_إنشاء_وما_لنورلب_ريكويست_ورل` | `uma.uma.create_uma_lnurlp_request_url` | دالة |
| `وما_وما_إنشاء_وما_ينفويك` | `uma.uma.create_uma_invoice` | دالة |
| `وما_وما_بارس_بوبكي_ريسبونس` | `uma.uma.parse_pubkey_response` | دالة |
| `وما_وما_بارس_بوست_ترانساكتيون_رد_نداء` | `uma.uma.parse_post_transaction_callback` | دالة |
| `وما_وما_بارس_بي_ريق_ريسبونس` | `uma.uma.parse_pay_req_response` | دالة |
| `وما_وما_بارس_بي_ريكويست` | `uma.uma.parse_pay_request` | دالة |
| `وما_وما_بارس_لنورلب_ريسبونس` | `uma.uma.parse_lnurlp_response` | دالة |
| `وما_وما_بارس_لنورلب_ريكويست` | `uma.uma.parse_lnurlp_request` | دالة |
| `وما_وما_جلب_فاسب_دومين_فروم_وما_ادريس` | `uma.uma.get_vasp_domain_from_uma_address` | دالة |
| `وما_وما_جين_فيتش_بوبليك_مفتاح_فور_فاسب` | `uma.uma.gen_fetch_public_key_for_vasp` | دالة |
| `وما_وما_جينيرات_نونك` | `uma.uma.generate_nonce` | دالة |
| `وما_وما_فيتش_بوبليك_مفتاح_فور_فاسب` | `uma.uma.fetch_public_key_for_vasp` | دالة |
| `وما_وما_فيريفي_بوست_ترانساكتيون_رد_نداء_سيجناتور` | `uma.uma.verify_post_transaction_callback_signature` | دالة |
| `وما_وما_فيريفي_بي_ريق_ريسبونس_باكينج_سيجناتوريس` | `uma.uma.verify_pay_req_response_backing_signatures` | دالة |
| `وما_وما_فيريفي_بي_ريق_ريسبونس_سيجناتور` | `uma.uma.verify_pay_req_response_signature` | دالة |
| `وما_وما_فيريفي_بي_ريكويست_باكينج_سيجناتوريس` | `uma.uma.verify_pay_request_backing_signatures` | دالة |
| `وما_وما_فيريفي_بي_ريكويست_سيجناتور` | `uma.uma.verify_pay_request_signature` | دالة |
| `وما_وما_فيريفي_وما_لنورلب_ريسبونس_باكينج_سيجناتوريس` | `uma.uma.verify_uma_lnurlp_response_backing_signatures` | دالة |
| `وما_وما_فيريفي_وما_لنورلب_ريسبونس_سيجناتور` | `uma.uma.verify_uma_lnurlp_response_signature` | دالة |
| `وما_وما_فيريفي_وما_لنورلب_كويري_باكينج_سيجناتوريس` | `uma.uma.verify_uma_lnurlp_query_backing_signatures` | دالة |
| `وما_وما_فيريفي_وما_لنورلب_كويري_سيجناتور` | `uma.uma.verify_uma_lnurlp_query_signature` | دالة |
| `وما_وما_فيريفي_وما_ينفويك_سيجناتور` | `uma.uma.verify_uma_invoice_signature` | دالة |
| `وما_وما_هل_وما_لنورلب_كويري` | `uma.uma.is_uma_lnurlp_query` | دالة |
| `وما_وما_ينفويك_كريتور_I_وما_ينفويك_كريتور` | `uma.uma_invoice_creator.IUmaInvoiceCreator` | دالة |
| `وما_وما_ينفويك_كريتور_I_وما_ينفويك_كريتور_إنشاء_وما_ينفويك` | `uma.uma_invoice_creator.IUmaInvoiceCreator.create_uma_invoice` | دالة |
| `وما_وما_ينفويك_كريتور_I_وما_ينفويك_كريتور_إنشاء_ينفويك_فور_سيتليمينت_لير` | `uma.uma_invoice_creator.IUmaInvoiceCreator.create_invoice_for_settlement_layer` | دالة |
| `وما_يكسيبتيونس_وما_استثناء` | `uma.exceptions.UmaException` | دالة |
| `وما_يكسيبتيونس_وما_استثناء_إلى_جسون` | `uma.exceptions.UmaException.to_json` | دالة |
| `وما_يكسيبتيونس_وما_استثناء_إلى_هتب_ستاتوس_كود` | `uma.exceptions.UmaException.to_http_status_code` | دالة |
| `وما_يكسيبتيونس_وما_استثناء_جلب_اديتيونال_بارامس` | `uma.exceptions.UmaException.get_additional_params` | دالة |
| `وما_يكسيبتيونس_وما_استثناء_فروم_جسون` | `uma.exceptions.UmaException.from_json` | دالة |
| `وما_يكسيبتيونس_ونسوبورتيد_فيرسيون_استثناء` | `uma.exceptions.UnsupportedVersionException` | دالة |
| `وما_يكسيبتيونس_ونسوبورتيد_فيرسيون_استثناء_جلب_اديتيونال_بارامس` | `uma.exceptions.UnsupportedVersionException.get_additional_params` | دالة |
| `وما_يكسيبتيونس_ينفاليد_ريكويست_استثناء` | `uma.exceptions.InvalidRequestException` | دالة |
| `وما_يكسيبتيونس_ينفاليد_سيجناتور_استثناء` | `uma.exceptions.InvalidSignatureException` | دالة |
| `وما_يكسيبتيونس_ينفاليد_كورينسي_استثناء` | `uma.exceptions.InvalidCurrencyException` | دالة |
| `وما_يكسيبتيونس_ينفاليد_نونك_استثناء` | `uma.exceptions.InvalidNonceException` | دالة |
| `وما_UMA_بروتوكول_فيرسيون` | `uma.UMA_PROTOCOL_VERSION` | ثابت |
| `وما_بروتوكول_بوست_تكس_رد_نداء_ترانساكتيون_ستاتوس_فيليد` | `uma.protocol.post_tx_callback.TransactionStatus.FAILED` | ثابت |
| `وما_بروتوكول_بوست_تكس_رد_نداء_ترانساكتيون_ستاتوس_كومبليتيد` | `uma.protocol.post_tx_callback.TransactionStatus.COMPLETED` | ثابت |
| `وما_بروتوكول_بيريق_MAJOR_فيرسيون` | `uma.protocol.payreq.MAJOR_VERSION` | ثابت |
| `وما_بروتوكول_بيريق_ريسبونس_MAJOR_فيرسيون` | `uma.protocol.payreq_response.MAJOR_VERSION` | ثابت |
| `وما_بروتوكول_كورينسي_MAJOR_فيرسيون` | `uma.protocol.currency.MAJOR_VERSION` | ثابت |
| `وما_فيرسيون_MAJOR_فيرسيون` | `uma.version.MAJOR_VERSION` | ثابت |
| `وما_فيرسيون_MINOR_فيرسيون` | `uma.version.MINOR_VERSION` | ثابت |
| `وما_فيرسيون_UMA_بروتوكول_فيرسيون` | `uma.version.UMA_PROTOCOL_VERSION` | ثابت |
| `وما_وما_UMA_بروتوكول_فيرسيون` | `uma.uma.UMA_PROTOCOL_VERSION` | ثابت |
