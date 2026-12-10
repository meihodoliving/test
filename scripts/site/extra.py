# -*- coding: utf-8 -*-
"""Contact form, company profile and children's-FAQ copy (5 languages).
Facts only: operator name / address / contact as shown in the footer. The
group capacity is computed from ROOMS in gen.py, never typed here."""

# Apps Script web app (業務管理) doPost: mails the enquiry to meihodoliving@gmail.com only.
ENDPOINT = 'https://script.google.com/macros/s/AKfycbzngBAvcdjcv5mk7f9avtE_RzhkHTu3i7Wl2DwvGH-8ghWAi5V6w_VN_as1S2VEvQmd/exec'
YOUTUBE = 'https://www.youtube.com/@meihodo'

T = {
'ja': dict(
 c_foot='お問い合わせ', co_foot='会社概要',
 ns='当フォームは、ご宿泊・体験・お食事に関するお客様からのお問い合わせ専用です。営業・勧誘・広告掲載・業務提携のご提案などには、お返事いたしかねます。あらかじめご了承ください。',
 h='お問い合わせ', lead='ご宿泊、体験、お食事、団体でのご利用などのご相談を承ります。下のフォーム、お電話、メールのいずれでもお問い合わせいただけます。',
 kind='ご用件', kinds=['ご宿泊について', '体験について', 'お食事について', '団体・法人・研修・修学旅行', 'その他'],
 name='お名前', email='メールアドレス', tel='電話番号', opt='任意', msg='お問い合わせ内容',
 send='送信する', sending='送信しています…',
 ok='送信しました。担当者より、メールでお返事いたします。',
 ng='送信できませんでした。お手数ですが、お電話またはメールでご連絡ください。',
 pv='ご記入いただいた内容は、お問い合わせへの回答のために利用します。', pv_link='プライバシーポリシー',
 direct='お電話・メール', hours='',
 g_h='団体・法人・研修・修学旅行のご利用',
 g_p='団体でのご宿泊、企業研修、修学旅行などのご利用を承っております。宿泊棟は{n}棟あり、あわせて約{max}名様がご宿泊いただけます。人数、日程、ご希望の体験やお食事を、フォームまたはお電話でお知らせください。',
 desc='鳴鳳堂（熊本県阿蘇市）へのお問い合わせページです。ご宿泊、体験、お食事、団体・法人・研修・修学旅行のご相談を、フォーム、お電話、メールで承ります。',
 co_h='会社概要', co_rows=[('商号', '株式会社鳴鳳堂'), ('所在地', '〒869-2231 熊本県阿蘇市永草1943-28'), ('設立', '2013年7月30日'), ('電話', '0967-24-5090'), ('メール', 'meihodoliving@gmail.com'), ('事業内容', '宿泊施設の運営、日本文化体験の提供、料亭の運営')],
 co_desc='株式会社鳴鳳堂（熊本県阿蘇市）の会社概要です。商号、所在地、設立、連絡先、事業内容を記載しています。',
 kids='体験は、小学生以上のお子様からご参加いただけます。小学生未満のお子様は、保護者の方に付き添ってご一緒いただけます。気になる点は、事前にご相談ください。'),
'en': dict(
 c_foot='Contact', co_foot='Company',
 ns="This form is for guests' enquiries about stays, experiences and dining only. We do not reply to sales, solicitation or advertising messages.",
 h='Contact', lead='Please contact us about stays, experiences, meals or group visits. You can use the form below, telephone or email.',
 kind='Subject', kinds=['Staying', 'Experiences', 'Meals', 'Groups, companies, training and school trips', 'Other'],
 name='Name', email='Email address', tel='Telephone', opt='optional', msg='Your message',
 send='Send', sending='Sending…',
 ok='Your message has been sent. We will reply by email.',
 ng='Your message could not be sent. Please contact us by telephone or email.',
 pv='We use what you enter here only to reply to your enquiry.', pv_link='Privacy Policy',
 direct='Telephone and email', hours='',
 g_h='Groups, companies, training and school trips',
 g_p='We accept group stays, company training and school trips. There are {n} private buildings, which together sleep about {max} guests. Please tell us the number of people, the dates, and the experiences and meals you would like, by the form or by telephone.',
 desc='Contact Meihodo in Aso, Kumamoto about stays, experiences, meals, and group, company, training or school-trip visits, by form, telephone or email.',
 co_h='Company', co_rows=[('Company name', 'Meihodo Co., Ltd. (株式会社鳴鳳堂)'), ('Address', '1943-28 Nagakusa, Aso City, Kumamoto 869-2231, Japan'), ('Established', '30 July 2013'), ('Telephone', '0967-24-5090'), ('Email', 'meihodoliving@gmail.com'), ('Business', 'Operation of accommodation, Japanese cultural experiences and a restaurant')],
 co_desc='Company profile of Meihodo Co., Ltd. in Aso, Kumamoto: company name, address, contact details and business.',
 kids='Children of primary-school age and older can take part in the experiences. Younger children are welcome to come along with a parent or guardian. Please ask us in advance if you have any concerns.'),
'zh-cn': dict(
 c_foot='联系我们', co_foot='公司概要',
 ns='本表单仅供客人咨询住宿、体验及餐饮事宜。对于推销、劝诱、广告刊登、业务合作提案等内容，恕不回复，敬请谅解。',
 h='联系我们', lead='关于住宿、体验、餐饮及团体使用等事宜，欢迎垂询。可通过下方表单、电话或电子邮件联系我们。',
 kind='咨询事项', kinds=['关于住宿', '关于体验', '关于餐饮', '团体・企业・研修・修学旅行', '其他'],
 name='姓名', email='电子邮箱', tel='电话号码', opt='选填', msg='咨询内容',
 send='发送', sending='正在发送…',
 ok='已发送。工作人员将通过电子邮件回复您。',
 ng='发送失败。烦请通过电话或电子邮件与我们联系。',
 pv='您填写的内容仅用于回复本次咨询。', pv_link='隐私政策',
 direct='电话・电子邮件', hours='',
 g_h='团体・企业・研修・修学旅行',
 g_p='我们接待团体住宿、企业研修及修学旅行。住宿楼共{n}栋，合计可入住约{max}位。请通过表单或电话告知人数、日期以及希望的体验和餐饮。',
 desc='鸣凤堂（熊本县阿苏市）的联系页面。可通过表单、电话或电子邮件咨询住宿、体验、餐饮以及团体・企业・研修・修学旅行事宜。',
 co_h='公司概要', co_rows=[('公司名称', '株式会社鸣凤堂（株式会社鳴鳳堂）'), ('所在地', '〒869-2231 熊本县阿苏市永草1943-28'), ('成立', '2013年7月30日'), ('电话', '0967-24-5090'), ('电子邮箱', 'meihodoliving@gmail.com'), ('业务内容', '住宿设施的运营、日本文化体验的提供、料亭的运营')],
 co_desc='株式会社鸣凤堂（熊本县阿苏市）的公司概要，包括公司名称、所在地、联系方式及业务内容。',
 kids='小学生及以上的孩子可以参加体验。未上小学的孩子可由监护人陪同一起前来。如有疑问，请事先咨询。'),
'zh-tw': dict(
 c_foot='聯絡我們', co_foot='公司概要',
 ns='本表單僅供客人洽詢住宿、體驗及餐飲事宜。對於推銷、勸誘、廣告刊登、業務合作提案等內容，恕不回覆，敬請見諒。',
 h='聯絡我們', lead='關於住宿、體驗、餐飲及團體使用等事宜，歡迎洽詢。可透過下方表單、電話或電子郵件與我們聯絡。',
 kind='洽詢事項', kinds=['關於住宿', '關於體驗', '關於餐飲', '團體・企業・研修・修學旅行', '其他'],
 name='姓名', email='電子郵件', tel='電話號碼', opt='選填', msg='洽詢內容',
 send='送出', sending='傳送中…',
 ok='已送出。工作人員將以電子郵件回覆您。',
 ng='無法送出。煩請以電話或電子郵件與我們聯絡。',
 pv='您填寫的內容僅用於回覆本次洽詢。', pv_link='隱私權政策',
 direct='電話・電子郵件', hours='',
 g_h='團體・企業・研修・修學旅行',
 g_p='我們接待團體住宿、企業研修及修學旅行。住宿棟共{n}棟，合計可入住約{max}位。請透過表單或電話告知人數、日期以及希望的體驗與餐飲。',
 desc='鳴鳳堂（熊本縣阿蘇市）的聯絡頁面。可透過表單、電話或電子郵件洽詢住宿、體驗、餐飲以及團體・企業・研修・修學旅行事宜。',
 co_h='公司概要', co_rows=[('公司名稱', '株式會社鳴鳳堂'), ('所在地', '〒869-2231 熊本縣阿蘇市永草1943-28'), ('設立', '2013年7月30日'), ('電話', '0967-24-5090'), ('電子郵件', 'meihodoliving@gmail.com'), ('業務內容', '住宿設施的營運、日本文化體驗的提供、料亭的營運')],
 co_desc='株式會社鳴鳳堂（熊本縣阿蘇市）的公司概要，包括公司名稱、所在地、聯絡方式及業務內容。',
 kids='小學生以上的孩子可以參加體驗。未上小學的孩子可由監護人陪同一起前來。如有疑問，請事先洽詢。'),
'ko': dict(
 c_foot='문의', co_foot='회사 개요',
 ns='이 양식은 숙박, 체험, 식사에 관한 고객 문의 전용입니다. 영업, 권유, 광고 게재, 업무 제휴 제안 등에는 답변드리지 않습니다. 양해 부탁드립니다.',
 h='문의', lead='숙박, 체험, 식사, 단체 이용 등에 대한 상담을 받고 있습니다. 아래 양식, 전화, 이메일 중 편하신 방법으로 문의해 주세요.',
 kind='문의 종류', kinds=['숙박에 대하여', '체험에 대하여', '식사에 대하여', '단체・법인・연수・수학여행', '기타'],
 name='성함', email='이메일 주소', tel='전화번호', opt='선택', msg='문의 내용',
 send='보내기', sending='보내는 중…',
 ok='전송되었습니다. 담당자가 이메일로 답변드리겠습니다.',
 ng='전송하지 못했습니다. 번거로우시겠지만 전화 또는 이메일로 연락해 주세요.',
 pv='입력하신 내용은 문의에 답변드리기 위해서만 이용합니다.', pv_link='개인정보 처리방침',
 direct='전화・이메일', hours='',
 g_h='단체・법인・연수・수학여행',
 g_p='단체 숙박, 기업 연수, 수학여행 등의 이용을 받고 있습니다. 숙박동은 {n}동이며, 모두 합쳐 약 {max}분이 숙박하실 수 있습니다. 인원, 일정, 희망하시는 체험과 식사를 양식 또는 전화로 알려 주세요.',
 desc='메이호도(구마모토현 아소시) 문의 페이지입니다. 숙박, 체험, 식사, 단체・법인・연수・수학여행에 대한 상담을 양식, 전화, 이메일로 받고 있습니다.',
 co_h='회사 개요', co_rows=[('상호', '주식회사 메이호도（株式会社鳴鳳堂）'), ('소재지', '〒869-2231 구마모토현 아소시 나가쿠사 1943-28'), ('설립', '2013년 7월 30일'), ('전화', '0967-24-5090'), ('이메일', 'meihodoliving@gmail.com'), ('사업 내용', '숙박 시설 운영, 일본 문화 체험 제공, 요정 운영')],
 co_desc='주식회사 메이호도(구마모토현 아소시)의 회사 개요입니다. 상호, 소재지, 연락처, 사업 내용을 기재하고 있습니다.',
 kids='체험은 초등학생 이상의 어린이부터 참가하실 수 있습니다. 초등학생 미만의 어린이는 보호자와 함께 동행하실 수 있습니다. 궁금한 점은 미리 상담해 주세요.'),
}

CSS = """<style>
.ct{padding-bottom:30px}.ct .ns{font-size:12.5px;line-height:1.9;letter-spacing:.04em;color:var(--kami2);margin:-18px 0 34px;padding:10px 14px;border-left:2px solid rgba(194,161,101,.45)}.ct .lead{font-size:14.5px;line-height:2.1;letter-spacing:.05em;color:var(--kami);margin:0 0 34px}
.ct form{display:grid;gap:22px}.ct label{display:block;font-size:13px;letter-spacing:.16em;color:var(--kin);margin:0 0 8px}
.ct label small{margin-left:10px;font-size:11px;letter-spacing:.08em;color:var(--kami2);opacity:.8}
.ct input,.ct select,.ct textarea{width:100%;box-sizing:border-box;padding:13px 14px;border:1px solid rgba(194,161,101,.35);background:rgba(5,7,12,.55);color:var(--kami);font:300 16px/1.7 inherit;font-family:inherit;border-radius:0;-webkit-appearance:none;appearance:none}
.ct select{background-image:linear-gradient(45deg,transparent 50%,#c2a165 50%),linear-gradient(135deg,#c2a165 50%,transparent 50%);background-position:calc(100% - 20px) 50%,calc(100% - 14px) 50%;background-size:6px 6px;background-repeat:no-repeat}
.ct textarea{min-height:190px;resize:vertical}.ct input:focus,.ct select:focus,.ct textarea:focus{outline:none;border-color:#c2a165}
.ct .hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.ct button{justify-self:center;min-width:200px;min-height:50px;padding:0 30px;border:1px solid rgba(194,161,101,.6);background:transparent;color:var(--kami);font:400 14px/1 inherit;font-family:inherit;letter-spacing:.3em;cursor:pointer;transition:background .5s,border-color .5s}
.ct button:hover{background:rgba(194,161,101,.12);border-color:#c2a165}.ct button[disabled]{opacity:.5;cursor:default}
.ct .st{min-height:1.8em;margin:0;text-align:center;font-size:14px;line-height:1.9;letter-spacing:.05em;color:var(--kami)}
.ct .pvn{margin:0;text-align:center;font-size:12.5px;line-height:1.9;color:var(--kami2)}
.ct a{color:inherit;text-decoration:underline;text-underline-offset:4px;text-decoration-color:rgba(194,161,101,.6)}
.ct h2{margin:60px 0 14px;font-weight:400;font-size:15px;letter-spacing:.24em;color:var(--kin)}
.ct p{font-size:14.5px;line-height:2.1;letter-spacing:.05em;color:var(--kami2);margin:0 0 10px}
.co dl{margin:0;border-top:1px solid var(--line)}.co dl div{display:grid;grid-template-columns:9em minmax(0,1fr);gap:18px;padding:16px 4px;border-bottom:1px solid var(--line);font-size:14.5px;line-height:1.9;letter-spacing:.05em}
.co dt{color:var(--kin)}.co dd{margin:0;color:var(--kami)}.co a{color:inherit;text-decoration:underline;text-underline-offset:4px;text-decoration-color:rgba(194,161,101,.6)}
@media (max-width:600px){.co dl div{grid-template-columns:minmax(0,1fr);gap:2px}.ph2 h1{letter-spacing:.16em;padding-left:.16em;font-size:26px}}
</style>"""

JS = """<script>
{
  const f=document.getElementById('cf'),st=document.getElementById('cst'),b=f.querySelector('button');
  f.addEventListener('submit',async e=>{
    e.preventDefault();
    if(b.disabled)return;
    b.disabled=true;st.textContent=f.dataset.sending;
    try{
      const r=await fetch(f.action,{method:'POST',body:new URLSearchParams(new FormData(f))});
      const j=await r.json();
      if(!j.ok)throw 0;
      st.textContent=f.dataset.ok;f.reset();
    }catch(_){st.textContent=f.dataset.ng;b.disabled=false}
  });
}
</script>"""
