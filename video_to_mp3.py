import os
import subprocess

files=os.listdir("Videos")
for file in files:
    tutorial_part = file.split(" -")[1]
    tutorial_number = tutorial_part.split("#")[1].strip()
    print(tutorial_number)
    file_name=file.split(" Sigma Web Development Course")[0]
    print(file_name)
    subprocess.run(["ffmpeg","-i",f"Videos/{file}",f"audios/{tutorial_number}_{file_name}.mp3"])