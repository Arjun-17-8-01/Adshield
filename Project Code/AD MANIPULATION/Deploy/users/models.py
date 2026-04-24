from django.db import models
from django.contrib.auth.models import User
from PIL import Image


# Extending User Model Using a One-To-One Link
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    avatar = models.ImageField(default='default.jpg', upload_to='profile_images')
    bio = models.TextField()

    def __str__(self):
        return self.user.username

    # resizing images
    def save(self, *args, **kwargs):
        super().save()

        img = Image.open(self.avatar.path)

        if img.height > 100 or img.width > 100:
            new_img = (100, 100)
            img.thumbnail(new_img)
            img.save(self.avatar.path)

from django.db import models

class AndroidRansomwareData(models.Model):
    CPU_Usage = models.FloatField()
    Memory_Usage_MB = models.FloatField()
    Disk_IO_MBps = models.FloatField()
    Network_In_KBps = models.FloatField()
    Network_Out_KBps = models.FloatField()
    Num_Permissions_Used = models.IntegerField()
    Num_API_Calls = models.IntegerField()
    Encryption_Activity_Score = models.FloatField()
    File_Access_Rate = models.FloatField()
    Process_Creation_Rate = models.FloatField()
    Battery_Drain_mAh = models.FloatField()
    Num_SMS_Sent = models.IntegerField()
    Num_Calls_Made = models.IntegerField()
    Hidden_File_Rate = models.FloatField()
    Stealth_Level = models.FloatField()
    
    Attack_Type = models.CharField(max_length=50)  # Will store 'CryptoLocker', 'WannaCry', etc.

    def __str__(self):
        return f"{self.Attack_Type} Detection"


