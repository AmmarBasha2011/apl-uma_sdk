"""مولّد تلقائياً — مكتبة uma_sdk لـ APL.

مكتبة uma للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uma، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UMA_SDK_FUNCS = {
    "وما_JSO_نابل_JSO_نابل": "uma.JSONable.JSONable",
    "وما_JSO_نابل_JSO_نابل_إلى_جسون": "uma.JSONable.JSONable.to_json",
    "وما_JSO_نابل_JSO_نابل_إلى_قاموس": "uma.JSONable.JSONable.to_dict",
    "وما_JSO_نابل_JSO_نابل_فروم_جسون": "uma.JSONable.JSONable.from_json",
    "وما_بروتوكول_باكينج_سيجناتور_باكينج_سيجناتور": "uma.protocol.backing_signature.BackingSignature",
    "وما_بروتوكول_بوبكي_ريسبونس_بوبكي_ريسبونس": "uma.protocol.pubkey_response.PubkeyResponse",
    "وما_بروتوكول_بوبكي_ريسبونس_بوبكي_ريسبونس_إلى_قاموس": "uma.protocol.pubkey_response.PubkeyResponse.to_dict",
    "وما_بروتوكول_بوبكي_ريسبونس_بوبكي_ريسبونس_جلب_سيجنينج_بوبكي": "uma.protocol.pubkey_response.PubkeyResponse.get_signing_pubkey",
    "وما_بروتوكول_بوبكي_ريسبونس_بوبكي_ريسبونس_جلب_ينكريبتيون_بوبكي": "uma.protocol.pubkey_response.PubkeyResponse.get_encryption_pubkey",
    "وما_بروتوكول_بوست_تكس_رد_نداء_بوست_ترانساكتيون_رد_نداء": "uma.protocol.post_tx_callback.PostTransactionCallback",
    "وما_بروتوكول_بوست_تكس_رد_نداء_بوست_ترانساكتيون_رد_نداء_سيجنابل_بيلود": "uma.protocol.post_tx_callback.PostTransactionCallback.signable_payload",
    "وما_بروتوكول_بوست_تكس_رد_نداء_ترانساكتيون_ستاتوس": "uma.protocol.post_tx_callback.TransactionStatus",
    "وما_بروتوكول_بوست_تكس_رد_نداء_وتكسو_ويث_اماونت": "uma.protocol.post_tx_callback.UtxoWithAmount",
    "وما_بروتوكول_بير_بيانات_إنشاء_بير_بيانات": "uma.protocol.payer_data.create_payer_data",
    "وما_بروتوكول_بير_بيانات_كومبليانك_بير_بيانات": "uma.protocol.payer_data.CompliancePayerData",
    "وما_بروتوكول_بير_بيانات_كومبليانك_فروم_بير_بيانات": "uma.protocol.payer_data.compliance_from_payer_data",
    "وما_بروتوكول_بيريق_بي_ريكويست": "uma.protocol.payreq.PayRequest",
    "وما_بروتوكول_بيريق_بي_ريكويست_ألحق_باكينج_سيجناتور": "uma.protocol.payreq.PayRequest.append_backing_signature",
    "وما_بروتوكول_بيريق_بي_ريكويست_إلى_ريكويست_بارامس": "uma.protocol.payreq.PayRequest.to_request_params",
    "وما_بروتوكول_بيريق_بي_ريكويست_إلى_قاموس": "uma.protocol.payreq.PayRequest.to_dict",
    "وما_بروتوكول_بيريق_بي_ريكويست_سيجنابل_بيلود": "uma.protocol.payreq.PayRequest.signable_payload",
    "وما_بروتوكول_بيريق_بي_ريكويست_فروم_جسون": "uma.protocol.payreq.PayRequest.from_json",
    "وما_بروتوكول_بيريق_بي_ريكويست_فروم_ريكويست_بارامس": "uma.protocol.payreq.PayRequest.from_request_params",
    "وما_بروتوكول_بيريق_بي_ريكويست_هل_وما_ريكويست": "uma.protocol.payreq.PayRequest.is_uma_request",
    "وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس": "uma.protocol.payreq_response.PayReqResponse",
    "وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_ألحق_باكينج_سيجناتور": "uma.protocol.payreq_response.PayReqResponse.append_backing_signature",
    "وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_إلى_قاموس": "uma.protocol.payreq_response.PayReqResponse.to_dict",
    "وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_بيمينت_معلومات": "uma.protocol.payreq_response.PayReqResponsePaymentInfo",
    "وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_بيمينت_معلومات_إلى_قاموس": "uma.protocol.payreq_response.PayReqResponsePaymentInfo.to_dict",
    "وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_جلب_كومبليانك": "uma.protocol.payreq_response.PayReqResponse.get_compliance",
    "وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_كومبليانك": "uma.protocol.payreq_response.PayReqResponseCompliance",
    "وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_كومبليانك_سيجنابل_بيلود": "uma.protocol.payreq_response.PayReqResponseCompliance.signable_payload",
    "وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_كومبليانك_فروم_بي_بيانات": "uma.protocol.payreq_response.PayReqResponseCompliance.from_payee_data",
    "وما_بروتوكول_بيريق_ريسبونس_بي_ريق_ريسبونس_هل_وما_ريسبونس": "uma.protocol.payreq_response.PayReqResponse.is_uma_response",
    "وما_بروتوكول_سيتليمينت_سيتليمينت_اسيت": "uma.protocol.settlement.SettlementAsset",
    "وما_بروتوكول_سيتليمينت_سيتليمينت_خيار": "uma.protocol.settlement.SettlementOption",
    "وما_بروتوكول_سيتليمينت_سيتليمينت_معلومات": "uma.protocol.settlement.SettlementInfo",
    "وما_بروتوكول_ف_0_بيريق_بي_ريكويست": "uma.protocol.v0.payreq.PayRequest",
    "وما_بروتوكول_ف_0_كورينسي_كورينسي": "uma.protocol.v0.currency.Currency",
    "وما_بروتوكول_ف_1_بيريق_بي_ريكويست": "uma.protocol.v1.payreq.PayRequest",
    "وما_بروتوكول_ف_1_بيريق_بي_ريكويست_إلى_قاموس": "uma.protocol.v1.payreq.PayRequest.to_dict",
    "وما_بروتوكول_ف_1_كورينسي_كورينسي": "uma.protocol.v1.currency.Currency",
    "وما_بروتوكول_ف_1_كورينسي_كورينسي_إلى_قاموس": "uma.protocol.v1.currency.Currency.to_dict",
    "وما_بروتوكول_كاونتيربارتي_بيانات_إنشاء_كاونتيربارتي_بيانات_خيارات": "uma.protocol.counterparty_data.create_counterparty_data_options",
    "وما_بروتوكول_كاونتيربارتي_بيانات_كاونتيربارتي_بيانات_خيار": "uma.protocol.counterparty_data.CounterpartyDataOption",
    "وما_بروتوكول_كاونتيربارتي_بيانات_كاونتيربارتي_بيانات_مفاتيح": "uma.protocol.counterparty_data.CounterpartyDataKeys",
    "وما_بروتوكول_كورينسي_كورينسي": "uma.protocol.currency.Currency",
    "وما_بروتوكول_كورينسي_كورينسي_إلى_قاموس": "uma.protocol.currency.Currency.to_dict",
    "وما_بروتوكول_كورينسي_كورينسي_فروم_جسون": "uma.protocol.currency.Currency.from_json",
    "وما_بروتوكول_كيك_ستاتوس_كيك_ستاتوس": "uma.protocol.kyc_status.KycStatus",
    "وما_بروتوكول_كيك_ستاتوس_كيك_ستاتوس_إلى_بايتات": "uma.protocol.kyc_status.KycStatus.to_bytes",
    "وما_بروتوكول_كيك_ستاتوس_كيك_ستاتوس_فروم_بايتات": "uma.protocol.kyc_status.KycStatus.from_bytes",
    "وما_بروتوكول_لنورلب_ريسبونس_لنورل_كومبليانك_ريسبونس": "uma.protocol.lnurlp_response.LnurlComplianceResponse",
    "وما_بروتوكول_لنورلب_ريسبونس_لنورلب_ريسبونس": "uma.protocol.lnurlp_response.LnurlpResponse",
    "وما_بروتوكول_لنورلب_ريسبونس_لنورلب_ريسبونس_ألحق_باكينج_سيجناتور": "uma.protocol.lnurlp_response.LnurlpResponse.append_backing_signature",
    "وما_بروتوكول_لنورلب_ريسبونس_لنورلب_ريسبونس_سيجنابل_بيلود": "uma.protocol.lnurlp_response.LnurlpResponse.signable_payload",
    "وما_بروتوكول_لنورلب_ريسبونس_لنورلب_ريسبونس_هل_وما_ريسبونس": "uma.protocol.lnurlp_response.LnurlpResponse.is_uma_response",
    "وما_بروتوكول_لنورلب_ريكويست_لنورلب_ريكويست": "uma.protocol.lnurlp_request.LnurlpRequest",
    "وما_بروتوكول_لنورلب_ريكويست_لنورلب_ريكويست_ألحق_باكينج_سيجناتور": "uma.protocol.lnurlp_request.LnurlpRequest.append_backing_signature",
    "وما_بروتوكول_لنورلب_ريكويست_لنورلب_ريكويست_سيجنابل_بيلود": "uma.protocol.lnurlp_request.LnurlpRequest.signable_payload",
    "وما_بروتوكول_لنورلب_ريكويست_لنورلب_ريكويست_هل_وما_ريكويست": "uma.protocol.lnurlp_request.LnurlpRequest.is_uma_request",
    "وما_بروتوكول_لنورلب_ريكويست_لنورلب_ريكويست_ينكود_إلى_ورل": "uma.protocol.lnurlp_request.LnurlpRequest.encode_to_url",
    "وما_بروتوكول_ينفويك_ينفويك": "uma.protocol.invoice.Invoice",
    "وما_بروتوكول_ينفويك_ينفويك_إلى_بيتش_32_نص": "uma.protocol.invoice.Invoice.to_bech32_string",
    "وما_بروتوكول_ينفويك_ينفويك_تلف_طبّق": "uma.protocol.invoice.Invoice.tlv_map",
    "وما_بروتوكول_ينفويك_ينفويك_فروم_بيتش_32_نص": "uma.protocol.invoice.Invoice.from_bech32_string",
    "وما_بروتوكول_ينفويك_ينفويك_كاونتيربارتي_بيانات_خيارات": "uma.protocol.invoice.InvoiceCounterpartyDataOptions",
    "وما_بروتوكول_ينفويك_ينفويك_كاونتيربارتي_بيانات_خيارات_إلى_بايتات": "uma.protocol.invoice.InvoiceCounterpartyDataOptions.to_bytes",
    "وما_بروتوكول_ينفويك_ينفويك_كاونتيربارتي_بيانات_خيارات_فروم_بايتات": "uma.protocol.invoice.InvoiceCounterpartyDataOptions.from_bytes",
    "وما_بروتوكول_ينفويك_ينفويك_كورينسي": "uma.protocol.invoice.InvoiceCurrency",
    "وما_بروتوكول_ينفويك_ينفويك_كورينسي_تلف_طبّق": "uma.protocol.invoice.InvoiceCurrency.tlv_map",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_اسينك_بوبليك_مفتاح_ذاكرة_مؤقتة": "uma.public_key_cache.IAsyncPublicKeyCache",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_اسينك_بوبليك_مفتاح_ذاكرة_مؤقتة_جين_أضف_بوبليك_مفتاح_فور_فاسب": "uma.public_key_cache.IAsyncPublicKeyCache.gen_add_public_key_for_vasp",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_اسينك_بوبليك_مفتاح_ذاكرة_مؤقتة_جين_احذف_بوبليك_مفتاح_فور_فاسب": "uma.public_key_cache.IAsyncPublicKeyCache.gen_remove_public_key_for_vasp",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_اسينك_بوبليك_مفتاح_ذاكرة_مؤقتة_جين_امسح": "uma.public_key_cache.IAsyncPublicKeyCache.gen_clear",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_اسينك_بوبليك_مفتاح_ذاكرة_مؤقتة_جين_فيتش_بوبليك_مفتاح_فور_فاسب": "uma.public_key_cache.IAsyncPublicKeyCache.gen_fetch_public_key_for_vasp",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_بوبليك_مفتاح_ذاكرة_مؤقتة": "uma.public_key_cache.IPublicKeyCache",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_بوبليك_مفتاح_ذاكرة_مؤقتة_أضف_بوبليك_مفتاح_فور_فاسب": "uma.public_key_cache.IPublicKeyCache.add_public_key_for_vasp",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_بوبليك_مفتاح_ذاكرة_مؤقتة_احذف_بوبليك_مفتاح_فور_فاسب": "uma.public_key_cache.IPublicKeyCache.remove_public_key_for_vasp",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_بوبليك_مفتاح_ذاكرة_مؤقتة_امسح": "uma.public_key_cache.IPublicKeyCache.clear",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_I_بوبليك_مفتاح_ذاكرة_مؤقتة_فيتش_بوبليك_مفتاح_فور_فاسب": "uma.public_key_cache.IPublicKeyCache.fetch_public_key_for_vasp",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_ين_ميموري_بوبليك_مفتاح_ذاكرة_مؤقتة": "uma.public_key_cache.InMemoryPublicKeyCache",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_ين_ميموري_بوبليك_مفتاح_ذاكرة_مؤقتة_أضف_بوبليك_مفتاح_فور_فاسب": "uma.public_key_cache.InMemoryPublicKeyCache.add_public_key_for_vasp",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_ين_ميموري_بوبليك_مفتاح_ذاكرة_مؤقتة_احذف_بوبليك_مفتاح_فور_فاسب": "uma.public_key_cache.InMemoryPublicKeyCache.remove_public_key_for_vasp",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_ين_ميموري_بوبليك_مفتاح_ذاكرة_مؤقتة_امسح": "uma.public_key_cache.InMemoryPublicKeyCache.clear",
    "وما_بوبليك_مفتاح_ذاكرة_مؤقتة_ين_ميموري_بوبليك_مفتاح_ذاكرة_مؤقتة_فيتش_بوبليك_مفتاح_فور_فاسب": "uma.public_key_cache.InMemoryPublicKeyCache.fetch_public_key_for_vasp",
    "وما_تلف_وتيلس_TLV_كودابل": "uma.tlv_utils.TLVCodable",
    "وما_تلف_وتيلس_TLV_كودابل_إلى_تلف": "uma.tlv_utils.TLVCodable.to_tlv",
    "وما_تلف_وتيلس_TLV_كودابل_تلف_طبّق": "uma.tlv_utils.TLVCodable.tlv_map",
    "وما_تلف_وتيلس_TLV_كودابل_فروم_تلف": "uma.tlv_utils.TLVCodable.from_tlv",
    "وما_تلف_وتيلس_بيت_كودابل": "uma.tlv_utils.ByteCodable",
    "وما_تلف_وتيلس_بيت_كودابل_إلى_بايتات": "uma.tlv_utils.ByteCodable.to_bytes",
    "وما_تلف_وتيلس_بيت_كودابل_فروم_بايتات": "uma.tlv_utils.ByteCodable.from_bytes",
    "وما_تلف_وتيلس_ونوراب_نوع": "uma.tlv_utils.unwrap_type",
    "وما_جينيراتيد_يرورس_خطأ_ديتيلس": "uma.generated.errors.ErrorDetails",
    "وما_جينيراتيد_يرورس_خطأ_كود": "uma.generated.errors.ErrorCode",
    "وما_سيجنينج_وتيلس_سيجن_بيلود": "uma.signing_utils.sign_payload",
    "وما_سيرت_وتيلس_جلب_بوبكي": "uma.cert_utils.get_pubkey",
    "وما_سيرت_وتيلس_جلب_كس_509_سيرتس": "uma.cert_utils.get_x509_certs",
    "وما_فيرسيون_بارسيد_فيرسيون": "uma.version.ParsedVersion",
    "وما_فيرسيون_بارسيد_فيرسيون_حمّل": "uma.version.ParsedVersion.load",
    "وما_فيرسيون_جلب_سوبورتيد_ماجور_فيرسيونس": "uma.version.get_supported_major_versions",
    "وما_فيرسيون_جلب_سوبورتيد_ماجور_فيرسيونس_فروم_خطأ": "uma.version.get_supported_major_versions_from_error",
    "وما_فيرسيون_جلب_هيغيست_سوبورتيد_فيرسيون_فور_ماجور_فيرسيون": "uma.version.get_highest_supported_version_for_major_version",
    "وما_فيرسيون_سيليكت_لوير_فيرسيون": "uma.version.select_lower_version",
    "وما_فيرسيون_سيليكت_هيغيست_سوبورتيد_فيرسيون": "uma.version.select_highest_supported_version",
    "وما_فيرسيون_هل_فيرسيون_سوبورتيد": "uma.version.is_version_supported",
    "وما_نوع_وتيلس_لاشيء_ثروس": "uma.type_utils.none_throws",
    "وما_نونك_ذاكرة_مؤقتة_I_نونك_ذاكرة_مؤقتة": "uma.nonce_cache.INonceCache",
    "وما_نونك_ذاكرة_مؤقتة_I_نونك_ذاكرة_مؤقتة_بورج_نونسيس_ولدير_ثان": "uma.nonce_cache.INonceCache.purge_nonces_older_than",
    "وما_نونك_ذاكرة_مؤقتة_I_نونك_ذاكرة_مؤقتة_تشيك_اند_ساف_نونك": "uma.nonce_cache.INonceCache.check_and_save_nonce",
    "وما_نونك_ذاكرة_مؤقتة_ين_ميموري_نونك_ذاكرة_مؤقتة": "uma.nonce_cache.InMemoryNonceCache",
    "وما_نونك_ذاكرة_مؤقتة_ين_ميموري_نونك_ذاكرة_مؤقتة_بورج_نونسيس_ولدير_ثان": "uma.nonce_cache.InMemoryNonceCache.purge_nonces_older_than",
    "وما_نونك_ذاكرة_مؤقتة_ين_ميموري_نونك_ذاكرة_مؤقتة_تشيك_اند_ساف_نونك": "uma.nonce_cache.InMemoryNonceCache.check_and_save_nonce",
    "وما_ورلس_هل_دومين_لوكال": "uma.urls.is_domain_local",
    "وما_وما_إنشاء_بوبكي_ريسبونس": "uma.uma.create_pubkey_response",
    "وما_وما_إنشاء_بوست_ترانساكتيون_رد_نداء": "uma.uma.create_post_transaction_callback",
    "وما_وما_إنشاء_بي_ريق_ريسبونس": "uma.uma.create_pay_req_response",
    "وما_وما_إنشاء_بي_ريق_ريسبونس_فور_سيتليمينت_لير": "uma.uma.create_pay_req_response_for_settlement_layer",
    "وما_وما_إنشاء_بي_ريكويست": "uma.uma.create_pay_request",
    "وما_وما_إنشاء_بي_ريكويست_ويث_بير_بيانات": "uma.uma.create_pay_request_with_payer_data",
    "وما_وما_إنشاء_كومبليانك_بير_بيانات": "uma.uma.create_compliance_payer_data",
    "وما_وما_إنشاء_وما_لنورلب_ريسبونس": "uma.uma.create_uma_lnurlp_response",
    "وما_وما_إنشاء_وما_لنورلب_ريكويست_ورل": "uma.uma.create_uma_lnurlp_request_url",
    "وما_وما_إنشاء_وما_ينفويك": "uma.uma.create_uma_invoice",
    "وما_وما_بارس_بوبكي_ريسبونس": "uma.uma.parse_pubkey_response",
    "وما_وما_بارس_بوست_ترانساكتيون_رد_نداء": "uma.uma.parse_post_transaction_callback",
    "وما_وما_بارس_بي_ريق_ريسبونس": "uma.uma.parse_pay_req_response",
    "وما_وما_بارس_بي_ريكويست": "uma.uma.parse_pay_request",
    "وما_وما_بارس_لنورلب_ريسبونس": "uma.uma.parse_lnurlp_response",
    "وما_وما_بارس_لنورلب_ريكويست": "uma.uma.parse_lnurlp_request",
    "وما_وما_جلب_فاسب_دومين_فروم_وما_ادريس": "uma.uma.get_vasp_domain_from_uma_address",
    "وما_وما_جين_فيتش_بوبليك_مفتاح_فور_فاسب": "uma.uma.gen_fetch_public_key_for_vasp",
    "وما_وما_جينيرات_نونك": "uma.uma.generate_nonce",
    "وما_وما_فيتش_بوبليك_مفتاح_فور_فاسب": "uma.uma.fetch_public_key_for_vasp",
    "وما_وما_فيريفي_بوست_ترانساكتيون_رد_نداء_سيجناتور": "uma.uma.verify_post_transaction_callback_signature",
    "وما_وما_فيريفي_بي_ريق_ريسبونس_باكينج_سيجناتوريس": "uma.uma.verify_pay_req_response_backing_signatures",
    "وما_وما_فيريفي_بي_ريق_ريسبونس_سيجناتور": "uma.uma.verify_pay_req_response_signature",
    "وما_وما_فيريفي_بي_ريكويست_باكينج_سيجناتوريس": "uma.uma.verify_pay_request_backing_signatures",
    "وما_وما_فيريفي_بي_ريكويست_سيجناتور": "uma.uma.verify_pay_request_signature",
    "وما_وما_فيريفي_وما_لنورلب_ريسبونس_باكينج_سيجناتوريس": "uma.uma.verify_uma_lnurlp_response_backing_signatures",
    "وما_وما_فيريفي_وما_لنورلب_ريسبونس_سيجناتور": "uma.uma.verify_uma_lnurlp_response_signature",
    "وما_وما_فيريفي_وما_لنورلب_كويري_باكينج_سيجناتوريس": "uma.uma.verify_uma_lnurlp_query_backing_signatures",
    "وما_وما_فيريفي_وما_لنورلب_كويري_سيجناتور": "uma.uma.verify_uma_lnurlp_query_signature",
    "وما_وما_فيريفي_وما_ينفويك_سيجناتور": "uma.uma.verify_uma_invoice_signature",
    "وما_وما_هل_وما_لنورلب_كويري": "uma.uma.is_uma_lnurlp_query",
    "وما_وما_ينفويك_كريتور_I_وما_ينفويك_كريتور": "uma.uma_invoice_creator.IUmaInvoiceCreator",
    "وما_وما_ينفويك_كريتور_I_وما_ينفويك_كريتور_إنشاء_وما_ينفويك": "uma.uma_invoice_creator.IUmaInvoiceCreator.create_uma_invoice",
    "وما_وما_ينفويك_كريتور_I_وما_ينفويك_كريتور_إنشاء_ينفويك_فور_سيتليمينت_لير": "uma.uma_invoice_creator.IUmaInvoiceCreator.create_invoice_for_settlement_layer",
    "وما_يكسيبتيونس_وما_استثناء": "uma.exceptions.UmaException",
    "وما_يكسيبتيونس_وما_استثناء_إلى_جسون": "uma.exceptions.UmaException.to_json",
    "وما_يكسيبتيونس_وما_استثناء_إلى_هتب_ستاتوس_كود": "uma.exceptions.UmaException.to_http_status_code",
    "وما_يكسيبتيونس_وما_استثناء_جلب_اديتيونال_بارامس": "uma.exceptions.UmaException.get_additional_params",
    "وما_يكسيبتيونس_وما_استثناء_فروم_جسون": "uma.exceptions.UmaException.from_json",
    "وما_يكسيبتيونس_ونسوبورتيد_فيرسيون_استثناء": "uma.exceptions.UnsupportedVersionException",
    "وما_يكسيبتيونس_ونسوبورتيد_فيرسيون_استثناء_جلب_اديتيونال_بارامس": "uma.exceptions.UnsupportedVersionException.get_additional_params",
    "وما_يكسيبتيونس_ينفاليد_ريكويست_استثناء": "uma.exceptions.InvalidRequestException",
    "وما_يكسيبتيونس_ينفاليد_سيجناتور_استثناء": "uma.exceptions.InvalidSignatureException",
    "وما_يكسيبتيونس_ينفاليد_كورينسي_استثناء": "uma.exceptions.InvalidCurrencyException",
    "وما_يكسيبتيونس_ينفاليد_نونك_استثناء": "uma.exceptions.InvalidNonceException",
}

UMA_SDK_CONSTS = {
    "وما_UMA_بروتوكول_فيرسيون": "uma.UMA_PROTOCOL_VERSION",
    "وما_بروتوكول_بوست_تكس_رد_نداء_ترانساكتيون_ستاتوس_فيليد": "uma.protocol.post_tx_callback.TransactionStatus.FAILED",
    "وما_بروتوكول_بوست_تكس_رد_نداء_ترانساكتيون_ستاتوس_كومبليتيد": "uma.protocol.post_tx_callback.TransactionStatus.COMPLETED",
    "وما_بروتوكول_بيريق_MAJOR_فيرسيون": "uma.protocol.payreq.MAJOR_VERSION",
    "وما_بروتوكول_بيريق_ريسبونس_MAJOR_فيرسيون": "uma.protocol.payreq_response.MAJOR_VERSION",
    "وما_بروتوكول_كورينسي_MAJOR_فيرسيون": "uma.protocol.currency.MAJOR_VERSION",
    "وما_فيرسيون_MAJOR_فيرسيون": "uma.version.MAJOR_VERSION",
    "وما_فيرسيون_MINOR_فيرسيون": "uma.version.MINOR_VERSION",
    "وما_فيرسيون_UMA_بروتوكول_فيرسيون": "uma.version.UMA_PROTOCOL_VERSION",
    "وما_وما_UMA_بروتوكول_فيرسيون": "uma.uma.UMA_PROTOCOL_VERSION",
}

IMPORT_MODULES = ['uma', 'uma.JSONable', 'uma.cert_utils', 'uma.exceptions', 'uma.generated.errors', 'uma.nonce_cache', 'uma.protocol.backing_signature', 'uma.protocol.counterparty_data', 'uma.protocol.currency', 'uma.protocol.invoice', 'uma.protocol.kyc_status', 'uma.protocol.lnurlp_request', 'uma.protocol.lnurlp_response', 'uma.protocol.payer_data', 'uma.protocol.payreq', 'uma.protocol.payreq_response', 'uma.protocol.post_tx_callback', 'uma.protocol.pubkey_response', 'uma.protocol.settlement', 'uma.protocol.v0.currency', 'uma.protocol.v0.payreq', 'uma.protocol.v1.currency', 'uma.protocol.v1.payreq', 'uma.public_key_cache', 'uma.signing_utils', 'uma.tlv_utils', 'uma.type_utils', 'uma.uma', 'uma.uma_invoice_creator', 'uma.urls', 'uma.version']
IMPORT_CHECK = r"(?<![\w.])(?:uma)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UMA_SDK_HELP = [
    "# uma_sdk - مكتبة uma للغة APL",
]

_UMA_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uma_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UMA_SDK_CONSTS:
        return UMA_SDK_CONSTS[word]
    if word in UMA_SDK_FUNCS:
        return UMA_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UMA_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UMA_SDK_TOKEN.sub(_uma_sdk_replace, text)
