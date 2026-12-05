# مكتبة pyxero للغة APL

مكتبة xero للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xero`.

## التثبيت

```
عمار مكتبة تحميل pyxero
```

أو من داخل مشروعك:

```apl
استورد xero
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `xero`، فلازم تكون متسطبة:

```
pip install pyxero
```

## الكلمات اللي بتضيفها

**122 عنصراً عربياً** (الدوال: 63، الثوابت: 59).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسيرو_ابي_بروجيكت` | `xero.api.Project` | دالة |
| `كسيرو_ابي_بيرول` | `xero.api.Payroll` | دالة |
| `كسيرو_ابي_فيليس` | `xero.api.Files` | دالة |
| `كسيرو_ابي_كسيرو` | `xero.api.Xero` | دالة |
| `كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس` | `xero.auth.OAuth2PKCECredentials` | دالة |
| `كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس_انتظار_فور_رد_نداء` | `xero.auth.OAuth2PKCECredentials.wait_for_callback` | دالة |
| `كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس_جلب_توكين` | `xero.auth.OAuth2PKCECredentials.get_token` | دالة |
| `كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس_فيريفي_ورل` | `xero.auth.OAuth2PKCECredentials.verify_url` | دالة |
| `كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس_لوجون` | `xero.auth.OAuth2PKCECredentials.logon` | دالة |
| `كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس_هاندل_خطأ` | `xero.auth.OAuth2PKCECredentials.handle_error` | دالة |
| `كسيرو_اوث_O_اوث_2_كريدينتيالس` | `xero.auth.OAuth2Credentials` | دالة |
| `كسيرو_اوث_O_اوث_2_كريدينتيالس_جلب_تينانتس` | `xero.auth.OAuth2Credentials.get_tenants` | دالة |
| `كسيرو_اوث_O_اوث_2_كريدينتيالس_جينيرات_ورل` | `xero.auth.OAuth2Credentials.generate_url` | دالة |
| `كسيرو_اوث_O_اوث_2_كريدينتيالس_ريفريش` | `xero.auth.OAuth2Credentials.refresh` | دالة |
| `كسيرو_اوث_O_اوث_2_كريدينتيالس_ضبط_افتراضي_تينانت` | `xero.auth.OAuth2Credentials.set_default_tenant` | دالة |
| `كسيرو_اوث_O_اوث_2_كريدينتيالس_فيريفي` | `xero.auth.OAuth2Credentials.verify` | دالة |
| `كسيرو_اوث_O_اوث_2_كريدينتيالس_منتهي` | `xero.auth.OAuth2Credentials.expired` | دالة |
| `كسيرو_اوث_PKCE_اوث_ريسيفير` | `xero.auth.PKCEAuthReceiver` | دالة |
| `كسيرو_اوث_PKCE_اوث_ريسيفير_أغلق_سيرفير` | `xero.auth.PKCEAuthReceiver.close_server` | دالة |
| `كسيرو_اوث_PKCE_اوث_ريسيفير_دو_GET` | `xero.auth.PKCEAuthReceiver.do_GET` | دالة |
| `كسيرو_اوث_PKCE_اوث_ريسيفير_سيند_اكسيس_وك` | `xero.auth.PKCEAuthReceiver.send_access_ok` | دالة |
| `كسيرو_اوث_PKCE_اوث_ريسيفير_سيند_خطأ_باج` | `xero.auth.PKCEAuthReceiver.send_error_page` | دالة |
| `كسيرو_اوث_PKCE_اوث_ريسيفير_شوتدون` | `xero.auth.PKCEAuthReceiver.shutdown` | دالة |
| `كسيرو_اوث_بارتنير_كريدينتيالس` | `xero.auth.PartnerCredentials` | دالة |
| `كسيرو_اوث_بارتنير_كريدينتيالس_ريفريش` | `xero.auth.PartnerCredentials.refresh` | دالة |
| `كسيرو_اوث_بريفات_كريدينتيالس` | `xero.auth.PrivateCredentials` | دالة |
| `كسيرو_اوث_بوبليك_كريدينتيالس` | `xero.auth.PublicCredentials` | دالة |
| `كسيرو_اوث_بوبليك_كريدينتيالس_فيريفي` | `xero.auth.PublicCredentials.verify` | دالة |
| `كسيرو_اوث_بوبليك_كريدينتيالس_منتهي` | `xero.auth.PublicCredentials.expired` | دالة |
| `كسيرو_باسيماناجير_أساس_ماناجير` | `xero.basemanager.BaseManager` | دالة |
| `كسيرو_باسيماناجير_أساس_ماناجير_بريبار_فيلتيرينج_تاريخ` | `xero.basemanager.BaseManager.prepare_filtering_date` | دالة |
| `كسيرو_باسيماناجير_أساس_ماناجير_بوت_اتاتشمينت` | `xero.basemanager.BaseManager.put_attachment` | دالة |
| `كسيرو_باسيماناجير_أساس_ماناجير_جلب_اتاتشمينت` | `xero.basemanager.BaseManager.get_attachment` | دالة |
| `كسيرو_باسيماناجير_أساس_ماناجير_ساف_ور_بوت` | `xero.basemanager.BaseManager.save_or_put` | دالة |
| `كسيرو_باسيماناجير_أساس_ماناجير_قاموس_إلى_كسمل` | `xero.basemanager.BaseManager.dict_to_xml` | دالة |
| `كسيرو_بروجيكتماناجير_بروجيكت_ماناجير` | `xero.projectmanager.ProjectManager` | دالة |
| `كسيرو_بروجيكتماناجير_بروجيكت_ماناجير_إنشاء_ور_ساف` | `xero.projectmanager.ProjectManager.create_or_save` | دالة |
| `كسيرو_بروجيكتماناجير_بروجيكت_ماناجير_فيلينام` | `xero.projectmanager.ProjectManager.filename` | دالة |
| `كسيرو_بيرولماناجير_بيرول_ماناجير` | `xero.payrollmanager.PayrollManager` | دالة |
| `كسيرو_بيمينتماناجير_بيمينت_ماناجير` | `xero.paymentmanager.PaymentManager` | دالة |
| `كسيرو_فيليسماناجير_فيليس_ماناجير` | `xero.filesmanager.FilesManager` | دالة |
| `كسيرو_فيليسماناجير_فيليس_ماناجير_إنشاء_ور_ساف` | `xero.filesmanager.FilesManager.create_or_save` | دالة |
| `كسيرو_كونستانتس_كسيرو_سكوبيس` | `xero.constants.XeroScopes` | دالة |
| `كسيرو_ماناجير_ماناجير` | `xero.manager.Manager` | دالة |
| `كسيرو_وتيلس_بارس_تاريخ` | `xero.utils.parse_date` | دالة |
| `كسيرو_وتيلس_جسون_حمّل_وبجيكت_هوك` | `xero.utils.json_load_object_hook` | دالة |
| `كسيرو_وتيلس_ريسولف_وسير_اجينت` | `xero.utils.resolve_user_agent` | دالة |
| `كسيرو_وتيلس_سينجولار` | `xero.utils.singular` | دالة |
| `كسيرو_وتيلس_يسبلورال` | `xero.utils.isplural` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_استثناء` | `xero.exceptions.XeroException` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_استثناء_ونكنون` | `xero.exceptions.XeroExceptionUnknown` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_اكسيس_دينيد` | `xero.exceptions.XeroAccessDenied` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_باد_ريكويست` | `xero.exceptions.XeroBadRequest` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_تينانت_يد_نوت_ضبط` | `xero.exceptions.XeroTenantIdNotSet` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_فوربيدين` | `xero.exceptions.XeroForbidden` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_معدل_حد_يكسيديد` | `xero.exceptions.XeroRateLimitExceeded` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_نوت_افيلابل` | `xero.exceptions.XeroNotAvailable` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_نوت_فاوند` | `xero.exceptions.XeroNotFound` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_نوت_فيريفيد` | `xero.exceptions.XeroNotVerified` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_نوت_يمبليمينتيد` | `xero.exceptions.XeroNotImplemented` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_وناوثوريزيد` | `xero.exceptions.XeroUnauthorized` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_ونسوبورتيد_ميديا_نوع` | `xero.exceptions.XeroUnsupportedMediaType` | دالة |
| `كسيرو_يكسيبتيونس_كسيرو_ينتيرنال_خطأ` | `xero.exceptions.XeroInternalError` | دالة |
| `كسيرو_اوث_OAUTH_يكسبيري_ثوانٍ` | `xero.auth.OAUTH_EXPIRY_SECONDS` | ثابت |
| `كسيرو_اوث_XERO_BASE_URL` | `xero.auth.XERO_BASE_URL` | ثابت |
| `كسيرو_اوث_XERO_وث2_TOKEN_URL` | `xero.auth.XERO_OAUTH2_TOKEN_URL` | ثابت |
| `كسيرو_اوث_XERO_وث2_اوثوريز_URL` | `xero.auth.XERO_OAUTH2_AUTHORIZE_URL` | ثابت |
| `كسيرو_اوث_XERO_وث2_كونيكتيونس_URL` | `xero.auth.XERO_OAUTH2_CONNECTIONS_URL` | ثابت |
| `كسيرو_اوث_اكسيس_TOKEN_URL` | `xero.auth.ACCESS_TOKEN_URL` | ثابت |
| `كسيرو_اوث_اوثوريز_URL` | `xero.auth.AUTHORIZE_URL` | ثابت |
| `كسيرو_اوث_ريكويست_TOKEN_URL` | `xero.auth.REQUEST_TOKEN_URL` | ثابت |
| `كسيرو_اوث_سيجناتور_HMAC` | `xero.auth.SIGNATURE_HMAC` | ثابت |
| `كسيرو_اوث_سيجناتور_RSA` | `xero.auth.SIGNATURE_RSA` | ثابت |
| `كسيرو_اوث_سيجناتور_TYPE_AUTH_هيدير` | `xero.auth.SIGNATURE_TYPE_AUTH_HEADER` | ثابت |
| `كسيرو_بروجيكتماناجير_XERO_بروجيكتس_URL` | `xero.projectmanager.XERO_PROJECTS_URL` | ثابت |
| `كسيرو_بيرولماناجير_XERO_بيرول_URL` | `xero.payrollmanager.XERO_PAYROLL_URL` | ثابت |
| `كسيرو_بيمينتماناجير_XERO_API_URL` | `xero.paymentmanager.XERO_API_URL` | ثابت |
| `كسيرو_فيليسماناجير_XERO_FILES_URL` | `xero.filesmanager.XERO_FILES_URL` | ثابت |
| `كسيرو_كونستانتس_XERO_API_URL` | `xero.constants.XERO_API_URL` | ثابت |
| `كسيرو_كونستانتس_XERO_BASE_URL` | `xero.constants.XERO_BASE_URL` | ثابت |
| `كسيرو_كونستانتس_XERO_FILES_URL` | `xero.constants.XERO_FILES_URL` | ثابت |
| `كسيرو_كونستانتس_XERO_بروجيكتس_URL` | `xero.constants.XERO_PROJECTS_URL` | ثابت |
| `كسيرو_كونستانتس_XERO_بيرول_URL` | `xero.constants.XERO_PAYROLL_URL` | ثابت |
| `كسيرو_كونستانتس_XERO_وث2_TOKEN_URL` | `xero.constants.XERO_OAUTH2_TOKEN_URL` | ثابت |
| `كسيرو_كونستانتس_XERO_وث2_اوثوريز_URL` | `xero.constants.XERO_OAUTH2_AUTHORIZE_URL` | ثابت |
| `كسيرو_كونستانتس_XERO_وث2_كونيكتيونس_URL` | `xero.constants.XERO_OAUTH2_CONNECTIONS_URL` | ثابت |
| `كسيرو_كونستانتس_اكسيس_TOKEN_URL` | `xero.constants.ACCESS_TOKEN_URL` | ثابت |
| `كسيرو_كونستانتس_اوثوريز_URL` | `xero.constants.AUTHORIZE_URL` | ثابت |
| `كسيرو_كونستانتس_ريكويست_TOKEN_URL` | `xero.constants.REQUEST_TOKEN_URL` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_EMAIL` | `xero.constants.XeroScopes.EMAIL` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_FILES` | `xero.constants.XeroScopes.FILES` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_FILES_READ` | `xero.constants.XeroScopes.FILES_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اسيتس` | `xero.constants.XeroScopes.ASSETS` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اسيتس_READ` | `xero.constants.XeroScopes.ASSETS_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_اتاتشمينتس` | `xero.constants.XeroScopes.ACCOUNTING_ATTACHMENTS` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_اتاتشمينتس_READ` | `xero.constants.XeroScopes.ACCOUNTING_ATTACHMENTS_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_ترانساكتيونس` | `xero.constants.XeroScopes.ACCOUNTING_TRANSACTIONS` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_ترانساكتيونس_READ` | `xero.constants.XeroScopes.ACCOUNTING_TRANSACTIONS_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_جاورنالس_READ` | `xero.constants.XeroScopes.ACCOUNTING_JOURNALS_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_ريبورتس_READ` | `xero.constants.XeroScopes.ACCOUNTING_REPORTS_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_سيتينجس` | `xero.constants.XeroScopes.ACCOUNTING_SETTINGS` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_سيتينجس_READ` | `xero.constants.XeroScopes.ACCOUNTING_SETTINGS_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_كونتاكتس` | `xero.constants.XeroScopes.ACCOUNTING_CONTACTS` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_كونتاكتس_READ` | `xero.constants.XeroScopes.ACCOUNTING_CONTACTS_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بانكفيدس` | `xero.constants.XeroScopes.BANKFEEDS` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بروجيكتس` | `xero.constants.XeroScopes.PROJECTS` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بروجيكتس_READ` | `xero.constants.XeroScopes.PROJECTS_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بروفيل` | `xero.constants.XeroScopes.PROFILE` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_بيرونس` | `xero.constants.XeroScopes.PAYROLL_PAYRUNS` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_بيرونس_READ` | `xero.constants.XeroScopes.PAYROLL_PAYRUNS_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_بيسليب` | `xero.constants.XeroScopes.PAYROLL_PAYSLIP` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_بيسليب_READ` | `xero.constants.XeroScopes.PAYROLL_PAYSLIP_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_تيميشيتس` | `xero.constants.XeroScopes.PAYROLL_TIMESHEETS` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_تيميشيتس_READ` | `xero.constants.XeroScopes.PAYROLL_TIMESHEETS_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_سيتينجس` | `xero.constants.XeroScopes.PAYROLL_SETTINGS` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_سيتينجس_READ` | `xero.constants.XeroScopes.PAYROLL_SETTINGS_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_يمبلويس` | `xero.constants.XeroScopes.PAYROLL_EMPLOYEES` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_يمبلويس_READ` | `xero.constants.XeroScopes.PAYROLL_EMPLOYEES_READ` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_بيمينتسيرفيسيس` | `xero.constants.XeroScopes.PAYMENTSERVICES` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_وبينيد` | `xero.constants.XeroScopes.OPENID` | ثابت |
| `كسيرو_كونستانتس_كسيرو_سكوبيس_وفلين_اكسيس` | `xero.constants.XeroScopes.OFFLINE_ACCESS` | ثابت |
| `كسيرو_ماناجير_XERO_API_URL` | `xero.manager.XERO_API_URL` | ثابت |
