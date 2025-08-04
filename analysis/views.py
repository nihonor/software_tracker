# analysis/views.py

from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser
from rest_framework.response import Response
import pandas as pd

class UploadExcelView(APIView):
    parser_classes = [MultiPartParser]

    def post(self, request):
        file = request.FILES['file']
        df = pd.read_excel(file)

        df = df[['Software Name', 'Installed Version', 'Latest Version', 'Status']]
        updated = df[df['Status'] == 'Updated']
        outdated = df[df['Status'] == 'Outdated']

        status_counts = df['Status'].value_counts().to_dict()
        publishers = df['Software Name'].apply(lambda name: name.split()[0])  # basic publisher assumption
        publisher_data = publishers.value_counts().to_dict()

        return Response({
            'status_counts': status_counts,
            'publisher_data': publisher_data,
            'raw_data': df.to_dict(orient='records')
        })
