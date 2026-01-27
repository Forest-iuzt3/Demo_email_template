import smtplib
import json
from jinja2 import Template
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

load_dotenv()
template = '''
<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">

<meta name="viewport" content="width=device-width,initial-scale=1">

<style>
body { font-family: Arial, Helvetica, sans-serif; margin:0;
padding:0; background:#f4f6f8; color:#333; }
.container { width:100%; max-width:680px; margin:24px auto;

background:#ffffff; border-radius:8px; overflow:hidden; box-shadow:0 2px 6px rgba(0,0,0,0.08); }

.header { background:#0b74de; color:#fff; padding:18px
24px; }
.logo { font-weight:700; font-size:18px; }
.content { padding:20px 24px; }
.greeting { font-size:16px; margin-bottom:12px; }
.summary { background:#f7fbff; border:1px solid #e6f0fb;
padding:12px; border-radius:6px; margin-bottom:18px; }
.info { font-size:14px; color:#555; margin:4px 0; }

table { width:100%; border-collapse:collapse; margin-bottom:16px; }

th, td { padding:10px 12px; text-align:left; border-bottom:1px solid #e9eef5; font-size:14px; }

th { background:#f1f6fb; color:#0b4f8a; font-weight:600; }
.grade-good { color: #0b8a3d; font-weight:700; }
.grade-warning { color:#e09b00; font-weight:700; }
.grade-bad { color:#d64545; font-weight:700; }
.footer { font-size:13px; color:#777; padding:16px 24px;
background:#fafafa; border-top:1px solid #eee; }
.btn { display:inline-block; background:#0b74de;

color:#fff; padding:10px 14px; border-radius:6px; text-decoration:none; font-weight:600; margin-top:8px; }

@media (max-width:480px){ .container { margin:12px; } th,
td { padding:8px; } .header { padding:14px; } }
</style>
</head>
<body>
<div class="container" role="article" aria-label="Báo cáo
điểm học tập">

<div class="header">
<div class="logo">Báo cáo điểm học tập của học sinh</div>
      <p>{{ school_name }}</p>
</div>

<div class="content">
<div> 
    <img src="https://getmemetemplates.com/wp-content/uploads/2023/09/The-Rock-Reaction-Meme-Download-1-1024x1024.jpg" alt="Ảnh" style="width: 150px; height: auto; float: right; margin-left: 15px;">
</div>
<p class="greeting">Xin chào <strong>{{ student_name}}</strong>,</p>

<div class="summary">
<p class="info"><strong>Lớp:</strong> {{ class_name }}
&nbsp; | &nbsp; <strong>Học kỳ:</strong> {{ semester }} </p>
<p class="info"><strong>Người báo cáo:</strong> {{teacher_name }} &nbsp; | &nbsp; 
<strong>Ngày:</strong> {{report_date}}</p>
</div>
<p style="margin:0 0 8px 0; font-weight:600;">Bảng điểm chi
tiết:</p>
<table role="table" aria-label="Bảng điểm">
<thead>
<tr>
<th>Môn học</th>
<th>Điểm giữa kỳ</th>
<th>Điểm cuối kỳ</th>
<th>Điểm trung bình</th>
<th>Nhận xét</th>
</tr>
</thead>
<tbody>
{% for item in grades %}
<tr>
<td>{{ item.subject }}</td>
<td>{{ item.mid_term }}</td>
<td>{{ item.final }}</td>
<td>
{% if item.average >= 8.0 %}
<span class="grade-good">{{
'%.2f'|format(item.average) }}</span>
{% elif item.average >= 5.0 %}
<span class="grade-warning">{{

'%.2f'|format(item.average) }}</span>

{% else %}
<span class="grade-bad">{{
'%.2f'|format(item.average) }}</span>

{% endif %}
</td>
<td>{{ item.comment or '-' }}</td>

</tr>
{% endfor %}
</tbody>
</table>
<p style="margin:6px 0;"><strong>Điểm trung bình chung:</strong> 
<span style="font-weight:700;">{{gpa}}</span></p>
{% if advice %}
<div style="background:#fff7e6; border:1px solid #ffe6b8;
padding:12px; border-radius:6px; margin-top:10px;">
<p style="margin:0; font-weight:600;">Gợi ý / Khuyến nghị:</p>
<p style="margin:6px 0 0 0;">{{ advice }}</p>
</div>
{% endif %}
<p style="margin-top:14px;">Nếu bạn có câu hỏi hoặc cần thảo 
luận chi tiết, vui lòng liên hệ giáo viên chủ nhiệm.</p>
<a class="btn" href="{{ detailed_report_link }}">Xem chi tiết tại hệ
thống</a>
</div>
<div class="footer">
<div>Trường: <strong>{{ school_name }}</strong></div>
<div>Địa chỉ:
<figure style="text-align: center;"></figure> 
    <a href = 'https://www.google.com/maps/place/Tr%C6%B0%E1%BB%9Dng+THPT+M%E1%BA%A1c+%C4%90%C4%A9nh+Chi/@10.7547937,106.6320756,17z/data=!3m1!4b1!4m6!3m5!1s0x31752e83f94cfe2d:0xee5879ceacbd3e3b!8m2!3d10.7547937!4d106.6346505!16s%2Fg%2F11c5rzkqy9?entry=ttu&g_ep=EgoyMDI1MTIwMi4wIKXMDSoASAFQAw%3D%3D'>
        <img src ='https://tse2.mm.bing.net/th/id/OIP.CYHq_ocbUH2rdONDSjjVIwAAAA?cb=ucfimg2&ucfimg=1&rs=1&pid=ImgDetMain&o=7&rm=3' >
    </a>
    <figcaption>Trường THPT Unknown</figcaption>
</figure>
<div style="margin-top:6px;">Đây là email tự động. Vui lòng skhông trả lời trực tiếp vào email này.</div>
</div>
</div>
```
</body>
</html>

'''

# os.makedirs("emails_template/html_template", exist_ok=True)
# with open('emails_template/html_template/bao_diem.html', 'w', encoding='utf-8') as f:
#     f.write(template)  
#     print('Đã lưu dưới dạng html')

# os.makedirs("plain_text/html_template", exist_ok=True)
# with open('plain_text/html_template/bang_diem.html', 'w', encoding='utf-8') as f:
#     f.write(template)  
#     print('Đã lưu dưới dạng html')

# Đọc dữ liệu từ file JSON
with open('bao_diem.json', 'r', encoding='utf-8') as f:
    students = json.load(f)

# Đọc template HTML
with open('emails_template/html_template/bao_diem.html', 'r', encoding='utf-8') as f:
    template_str = f.read()

template = Template(template_str)

def load_user(file_path):
    file_path = 'bao_diem.json'
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        print("Không có file JSON")
        return []

receiver_list = load_user("bao_diem.json")


sender = os.getenv('email_user')
password = os.getenv('password')
subject = os.getenv('sub')


if receiver_list:
    for load_data in receiver_list:

        email_html_content = template.render(**load_data)

        # Lấy email người nhận
        receiver_email = load_data.get("email")

        if not receiver_email:
            print("Bỏ qua: thiếu email")
            continue

        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = sender
        msg['To'] = receiver_email

        part_html = MIMEText(email_html_content, 'html', 'utf-8')
        msg.attach(part_html)

        try:
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()
                server.login(sender, password)
                server.sendmail(sender, receiver_email, msg.as_string())
            print(f"Đã gửi thành công: {receiver_email}")

        except Exception as e:
            print(f"Lỗi gửi email cho {receiver_email}: {e}")

else:
    print("Không có dữ liệu")

