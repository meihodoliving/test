# -*- coding: utf-8 -*-
"""Privacy policy copy (5 languages) and labels for the cancellation block.
Facts only: operator name/address/contact as shown in the footer; the
cancellation figures themselves come from each language's FAQ entry."""

DATE = {'ja': '2024年4月1日 制定　2026年12月8日 改定', 'en': 'Established 1 April 2024. Revised 8 December 2026.',
        'zh-cn': '2024年4月1日 制定　2026年12月8日 修订', 'zh-tw': '2024年4月1日 制定　2026年12月8日 修訂',
        'ko': '2024년 4월 1일 제정　2026년 12월 8일 개정'}

PRIVACY = {
'ja': dict(h='プライバシーポリシー', small='PRIVACY POLICY', foot='プライバシーポリシー',
 lead='株式会社鳴鳳堂（以下「当社」）は、お客様の個人情報を次のとおり取り扱います。',
 secs=[
 ('取得する情報', ['ご予約、ご宿泊、体験のお申し込み、お問い合わせの際に、お名前、ご住所、電話番号、メールアドレス、ご利用の内容、ご要望などをお伺いします。',
   '日本国内に住所をお持ちでない外国籍のお客様には、旅館業法にもとづき、国籍と旅券番号を伺い、旅券の写しを保管します。']),
 ('利用の目的', ['ご予約の確認と、宿泊・体験・お食事のご提供', 'ご利用に関するご連絡と、お問い合わせへの回答', '法令にもとづく宿泊者名簿の作成と保管', '料金のご精算', 'サービスの見直しのための集計（個人を特定しない形で行います）']),
 ('第三者への提供', ['法令にもとづく場合を除き、ご本人の同意なく個人情報を第三者に提供しません。']),
 ('業務の委託', ['予約の受付や決済などの業務を外部の事業者に委託する場合があります。その場合は、必要な範囲の情報だけを預け、適切に管理されるよう監督します。']),
 ('管理', ['個人情報は、漏えい、紛失、改ざんが起きないよう管理し、不要になった情報は適切な方法で消去します。']),
 ('開示・訂正・削除のご請求', ['ご自身の個人情報の開示、訂正、利用の停止、削除を希望される場合は、下記の窓口までご連絡ください。ご本人であることを確認したうえで対応します。']),
 ('改定', ['この内容は、法令の変更などに応じて見直すことがあります。変更した場合は、このページでお知らせします。']),
 ],
 contact_h='お問い合わせ窓口', contact='株式会社鳴鳳堂<br>〒869-2231 熊本県阿蘇市永草1943-28<br>TEL 0967-24-5090<br>meihodoliving@gmail.com',
 desc='株式会社鳴鳳堂（熊本県阿蘇市）のプライバシーポリシーです。ご予約・ご宿泊・体験・お問い合わせの際に取得する個人情報の内容、利用の目的、第三者への提供、開示や訂正のご請求の窓口を記載しています。'),
'en': dict(h='Privacy Policy', small='PRIVACY POLICY', foot='Privacy Policy',
 lead='Meihodo Co., Ltd. ("we") handles guests\' personal information as set out below.',
 secs=[
 ('Information we collect', ['When you book, stay, apply for an experience or contact us, we ask for your name, address, telephone number, email address, the details of your booking and any requests.',
   'For guests of foreign nationality who have no address in Japan, we record nationality and passport number and keep a copy of the passport, as required by Japan\'s Inns and Hotels Act.']),
 ('How we use it', ['To confirm bookings and provide stays, experiences and meals', 'To contact you about your visit and answer enquiries', 'To keep the guest register required by law', 'To settle charges', 'To review our services using totals that do not identify individuals']),
 ('Sharing with third parties', ['We do not provide personal information to third parties without your consent, except where required by law.']),
 ('Outsourcing', ['We may entrust tasks such as taking bookings and processing payments to outside providers. In that case we pass on only the information needed and supervise its handling.']),
 ('Safekeeping', ['We manage personal information so that it is not leaked, lost or altered, and erase information we no longer need by appropriate means.']),
 ('Requests to see, correct or delete', ['To ask to see, correct, stop the use of or delete your personal information, please contact us at the address below. We will respond after confirming your identity.']),
 ('Changes', ['We may revise this policy when laws change or for similar reasons. Changes will be posted on this page.']),
 ],
 contact_h='Contact', contact='Meihodo Co., Ltd.<br>1943-28 Nagakusa, Aso City, Kumamoto 869-2231, Japan<br>TEL +81 967-24-5090<br>meihodoliving@gmail.com',
 desc='Privacy policy of Meihodo Co., Ltd. in Aso, Kumamoto: the personal information we collect for bookings, stays, experiences and enquiries, how it is used, sharing with third parties, and where to send requests.'),
'zh-cn': dict(h='隐私政策', small='PRIVACY POLICY', foot='隐私政策',
 lead='株式会社鸣凤堂（以下称“本公司”）按以下方式处理客人的个人信息。',
 secs=[
 ('收集的信息', ['在预约、住宿、申请体验及咨询时，我们会询问您的姓名、住址、电话号码、电子邮箱、预约内容及需求等。',
   '对于在日本国内没有住址的外国籍客人，我们将依据日本《旅馆业法》登记国籍和护照号码，并保存护照复印件。']),
 ('使用目的', ['确认预约，提供住宿、体验及餐饮', '就您的到访进行联系，并答复咨询', '依法制作并保存住宿者名簿', '结算费用', '为改进服务进行统计（以无法识别个人的形式进行）']),
 ('向第三方提供', ['除法律法规另有规定外，未经本人同意，不向第三方提供个人信息。']),
 ('业务委托', ['预约受理、支付结算等业务可能委托给外部经营者。届时仅提供必要范围内的信息，并对其管理进行监督。']),
 ('管理', ['我们对个人信息进行管理，防止泄露、丢失和篡改；不再需要的信息将以适当方式删除。']),
 ('查询、更正与删除', ['如需查询、更正、停止使用或删除本人的个人信息，请联系以下窗口。我们将在确认本人身份后处理。']),
 ('修订', ['本政策可能因法律法规变更等原因进行修订。如有变更，将在本页面公布。']),
 ],
 contact_h='咨询窗口', contact='株式会社鸣凤堂<br>〒869-2231 熊本县阿苏市永草1943-28<br>TEL +81 967-24-5090<br>meihodoliving@gmail.com',
 desc='株式会社鸣凤堂（熊本县阿苏市）的隐私政策。说明在预约、住宿、体验及咨询时收集的个人信息、使用目的、向第三方提供的情形，以及查询与更正的联系窗口。'),
'zh-tw': dict(h='隱私權政策', small='PRIVACY POLICY', foot='隱私權政策',
 lead='株式會社鳴鳳堂（以下稱「本公司」）依下列方式處理客人的個人資料。',
 secs=[
 ('蒐集的資料', ['在預約、住宿、申請體驗及洽詢時，我們會詢問您的姓名、地址、電話號碼、電子郵件、預約內容及需求等。',
   '對於在日本國內沒有住址的外國籍客人，我們將依日本《旅館業法》登記國籍與護照號碼，並保存護照影本。']),
 ('利用目的', ['確認預約，提供住宿、體驗及餐飲', '就您的到訪進行聯絡，並回覆洽詢', '依法製作並保存住宿者名簿', '結算費用', '為改進服務進行統計（以無法識別個人的形式進行）']),
 ('提供給第三方', ['除法令另有規定外，未經本人同意，不向第三方提供個人資料。']),
 ('業務委託', ['預約受理、付款結算等業務可能委託外部業者辦理。屆時僅提供必要範圍內的資料，並監督其管理。']),
 ('管理', ['我們對個人資料進行管理，防止外洩、遺失與竄改；不再需要的資料將以適當方式刪除。']),
 ('查詢、更正與刪除', ['如需查詢、更正、停止利用或刪除本人的個人資料，請聯絡以下窗口。我們將於確認本人身分後處理。']),
 ('修訂', ['本政策可能因法令變更等原因進行修訂。如有變更，將於本頁公告。']),
 ],
 contact_h='洽詢窗口', contact='株式會社鳴鳳堂<br>〒869-2231 熊本縣阿蘇市永草1943-28<br>TEL +81 967-24-5090<br>meihodoliving@gmail.com',
 desc='株式會社鳴鳳堂（熊本縣阿蘇市）的隱私權政策。說明在預約、住宿、體驗及洽詢時蒐集的個人資料、利用目的、提供給第三方的情形，以及查詢與更正的聯絡窗口。'),
'ko': dict(h='개인정보 처리방침', small='PRIVACY POLICY', foot='개인정보 처리방침',
 lead='주식회사 메이호도(이하 "당사")는 고객의 개인정보를 다음과 같이 취급합니다.',
 secs=[
 ('수집하는 정보', ['예약, 숙박, 체험 신청, 문의 시 성함, 주소, 전화번호, 이메일 주소, 이용 내용, 요청 사항 등을 여쭙니다.',
   '일본 국내에 주소가 없는 외국 국적 고객께는 일본 여관업법에 따라 국적과 여권 번호를 확인하고 여권 사본을 보관합니다.']),
 ('이용 목적', ['예약 확인 및 숙박·체험·식사 제공', '이용에 관한 연락 및 문의 답변', '법령에 따른 숙박자 명부 작성 및 보관', '요금 정산', '서비스 개선을 위한 집계(개인을 식별할 수 없는 형태로 진행합니다)']),
 ('제3자 제공', ['법령에 따른 경우를 제외하고, 본인의 동의 없이 개인정보를 제3자에게 제공하지 않습니다.']),
 ('업무 위탁', ['예약 접수나 결제 등의 업무를 외부 사업자에게 위탁하는 경우가 있습니다. 이 경우 필요한 범위의 정보만 맡기고 적절히 관리되도록 감독합니다.']),
 ('관리', ['개인정보가 유출, 분실, 변조되지 않도록 관리하며, 필요 없게 된 정보는 적절한 방법으로 삭제합니다.']),
 ('열람·정정·삭제 요청', ['본인의 개인정보 열람, 정정, 이용 정지, 삭제를 원하시는 경우 아래 창구로 연락해 주세요. 본인 확인 후 처리합니다.']),
 ('개정', ['이 내용은 법령 변경 등에 따라 수정될 수 있습니다. 변경 시 이 페이지에서 알려 드립니다.']),
 ],
 contact_h='문의 창구', contact='주식회사 메이호도<br>〒869-2231 구마모토현 아소시 나가쿠사 1943-28<br>TEL +81 967-24-5090<br>meihodoliving@gmail.com',
 desc='주식회사 메이호도(구마모토현 아소시)의 개인정보 처리방침입니다. 예약, 숙박, 체험, 문의 시 수집하는 개인정보의 내용, 이용 목적, 제3자 제공, 열람 및 정정 요청 창구를 안내합니다.'),
}

CANCEL = {
 'ja': dict(small='CANCELLATION', h='キャンセルについて', lead='ご宿泊のキャンセル料は次のとおりです。', q='キャンセルポリシー', more='ご予約についてのよくある質問'),
 'en': dict(small='CANCELLATION', h='Cancellation', lead='Cancellation charges for stays are as follows.', q='cancellation policy', more='Frequently asked questions about booking'),
 'zh-cn': dict(small='CANCELLATION', h='关于取消', lead='住宿的取消费用如下。', q='取消政策', more='关于预约的常见问题'),
 'zh-tw': dict(small='CANCELLATION', h='關於取消', lead='住宿的取消費用如下。', q='取消政策', more='關於預約的常見問題'),
 'ko': dict(small='CANCELLATION', h='취소 안내', lead='숙박 취소 수수료는 다음과 같습니다.', q='취소 규정', more='예약 관련 자주 묻는 질문'),
}
