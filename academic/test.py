# from minio import Minio

# client = Minio(
#     "play.min.io",
#     access_key="Q3AM3UQ867SPQQA43P2F",
#     secret_key="zuf+tfteSlswRu7BJ86wekitnifILbZam1KYY3TG",
#     secure=True
# )

# found = client.stat_object("diem-scan", "SV001_1.pdf")
# print(found)

from mongomodels import *

pdfs = PdfScan.objects()
for pdf in pdfs:
    print(pdf.MongoID, pdf.FileScan, pdf.Timestamp)