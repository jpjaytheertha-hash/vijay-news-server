"""Support promo: still slide + voice + channel bed -> mp4 in the stream's copy format.
Usage: python3 build.py slide.png voice.wav bed.wav out.mp4"""
import subprocess, sys
slide, voice, bed, out = sys.argv[1:5]
d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", voice]))
T = round(d + 2.6, 2)
fc = (f"[0:v]scale=1920:1080,fps=25,format=yuv420p,fade=t=in:d=0.4,fade=t=out:st={T-0.4}:d=0.4[vid];"
      f"[1:a]atrim=0:{T},afade=t=in:d=0.4,afade=t=out:st={T-1.5}:d=1.5,volume=0.16,aformat=sample_rates=44100:channel_layouts=stereo[m];"
      f"[2:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,adelay=1000|1000,aformat=sample_rates=44100:channel_layouts=stereo[v];"
      f"[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "25", "-t", str(T), "-i", slide,
    "-stream_loop", "-1", "-t", str(T), "-i", bed, "-i", voice, "-filter_complex", fc, "-map", "[vid]", "-map", "[a]", "-t", str(T),
    "-c:v", "libx264", "-profile:v", "high", "-level", "4.0", "-preset", "medium", "-crf", "20", "-g", "50",
    "-video_track_timescale", "12800", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2", "-movflags", "+faststart", out], check=True)
print(out, T, "s")
