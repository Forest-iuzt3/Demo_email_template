import os, smtplib, json
from dotenv import load_dotenv

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from jinja2 import Template

load_dotenv()

templ = '''
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Happy Birthday</title>
</head>
<body style="margin:0; padding:0; background:#f2f2f2;">
<table width="100%" cellpadding="0" cellspacing="0" style="background:#f2f2f2;">
<tr>
<td align="center">

<table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; font-family:Arial, sans-serif;">
  
  <!-- Header -->
  <tr>
    <td style="padding:20px; text-align:center;">
      <img src="https://tse2.mm.bing.net/th/id/OIP.5EHiGW3-dqlOs0X1LPo3JgHaGe?rs=1&pid=ImgDetMain&o=7&rm=3.png" width="150" alt="Logo"><br>
      <span style="font-size:13px; color:#666;">{{company}} – {{slogan}}</span>
    </td>
  </tr>

  <!-- Color line -->
  <tr>
    <td>
      <div style="height:6px; background:linear-gradient(to right,#2f80ed,#f2994a,#27ae60);"></div>
    </td>
  </tr>

  <!-- Content -->
  <tr>
    <td style="padding:30px; color:#333;">
      <p>Xin chào <b>{{name}}</b>,</p>

      <p>Hôm nay là một ngày đặc biệt 🎉</p>

      <p><b>CHÚC MỪNG SINH NHẬT!</b></p>

      <p>{{message}}</p>

      <p style="margin-top:20px;">
        <b>{{company}}</b> – Chúc thầy Hưng đạt giấc mơ nghề nghiệp và phát triển!
      </p>
    </td>
  </tr>

  <!-- Image -->
  <tr>
    <td align="center" style="padding-bottom:30px;">
      <img src="https://static.vecteezy.com/system/resources/previews/047/853/321/large_2x/hand-drawing-cartoon-birthday-sticker-set-cute-sticker-for-birthday-party-doodle-set-vector.jpg" width="350" alt="Birthday">
    </td>
  </tr>

</table>

</td>
</tr>
</table>
</body>
</html>

'''
# os.makedirs("emails_template/html_template", exist_ok=True)
# with open('emails_template/html_template/sn.html', 'w', encoding='utf-8') as f:
#     f.write(templ)  
#     print('Đã lưu dưới dạng html')

# os.makedirs("plain_text/html_template", exist_ok=True)
# with open('plain_text/html_template/sn.html', 'w', encoding='utf-8') as f:
#     f.write(templ)  
#     print('Đã lưu dưới dạng html')

# Đọc dữ liệu từ file JSON
with open('sn.json', 'r', encoding='utf-8') as f:
    students = json.load(f)

# Đọc template HTML
with open('emails_template/html_template/sn.html', 'r', encoding='utf-8') as f:
    template_str = f.read()

template = Template(template_str)

SENDER_EMAIL = os.getenv("email_user")
APP_PASSWORD = os.getenv("password")  
RECEIVER_EMAIL = os.getenv("email_receiver")

TEMPLATE_PATH = 'emails_template/html_template/sn.html'

with open("sn.json", "r", encoding="utf-8") as f:
    data = json.load(f)

with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
    html = f.read()


msg = MIMEMultipart("alternative")
msg["Subject"] = "Happy Birthday!"
msg["From"] = SENDER_EMAIL
msg["To"] = RECEIVER_EMAIL

msg.attach(MIMEText(html, "html"))

with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)
    server.send_message(msg)
    
    for stu in students:
        html = template.render(stu)

        msg = MIMEMultipart("alternative")
        msg["Subject"] = "Happy Birthday! 🎉"
        msg["From"] = SENDER_EMAIL
        msg["To"] = stu["email"]

        msg.attach(MIMEText(html, "html"))
        server.send_message(msg)


print("Email sent successfully!")
