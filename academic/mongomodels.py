from mongoengine import Document, StringField, DateTimeField, connect
from datetime import datetime
from bson import ObjectId

# Kết nối MongoDB local
connect(db="mydb", host="mongodb://localhost:27017/mydb")

class PdfScan(Document):
    meta = {'collection': 'pdf_scans'}
    MongoID = StringField(required=True)
    FileScan = StringField(required=True)
    Timestamp = DateTimeField(default=datetime.utcnow)

# Mongo Document
class TaiLieu(Document):
    meta = {'collection': 'tailieu'}
    MongoID = StringField(required=True)
    MAMH = StringField(required=True)
    MALTC = StringField(required=True)
    FileType = StringField(required=True)  # 'pdf' hoặc 'video'
    FileName = StringField(required=True)
    FilePath = StringField(required=True)
    Timestamp = DateTimeField(default=datetime.utcnow)

def add_pdf(MASV, MALTC, bucket="diem_scan"):
    """
    Thêm PDF mới vào MongoDB
    """
    mongo_id = str(ObjectId())
    file_path = f"minio://{bucket}/{MASV}_{MALTC}.pdf"
    timestamp = datetime.utcnow()
    
    pdf = PdfScan(
        MongoID=mongo_id,
        FileScan=file_path,
        Timestamp=timestamp
    )
    pdf.save()
    return pdf
