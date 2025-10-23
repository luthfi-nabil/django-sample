from django.shortcuts import render
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
# Create your views here.
def sample_with_folder(request):
    return render(request, 'SamplePage/index.html')

def sample_without_folder(request):
    return render(request, os.path.join(BASE_DIR, 'templates/SamplePage/index_without_folder.html'))