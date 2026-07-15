import os
import sys

VOICEOVER_DIR = 'c:/Users/lilit/Documents/trae_projects/AI Learning/footage/voiceover'
os.makedirs(VOICEOVER_DIR, exist_ok=True)

dialogues = [
    {
        'id': 'gezhu',
        'text': '替劫失败，躯壳无用，扔入万魔窟。',
        'voice': 'male',
        'description': '阁主宣读判词'
    },
    {
        'id': 'suyi',
        'text': '等等……你们搞献祭，连波形对冲的基本原理都不懂？亏你们还玩音乐。',
        'voice': 'female',
        'description': '素衣反驳'
    }
]

try:
    from elevenlabs import ElevenLabs, VoiceSettings
    
    client = ElevenLabs()
    
    for dialogue in dialogues:
        voice_id = "onwK4e9ZLuTAKqWW03F9" if dialogue['voice'] == 'male' else "EXAVITQu4vr4xnSDxMaL"
        
        print(f"Generating voiceover: {dialogue['description']}")
        
        audio = client.text_to_speech.convert(
            text=dialogue['text'],
            voice_id=voice_id,
            model_id="eleven_multilingual_v2",
            voice_settings=VoiceSettings(
                stability=0.6,
                similarity_boost=0.8,
                style=0.5,
                speed=0.9 if dialogue['voice'] == 'male' else 1.1
            )
        )
        
        output_path = f"{VOICEOVER_DIR}/{dialogue['id']}.mp3"
        with open(output_path, "wb") as f:
            for chunk in audio:
                f.write(chunk)
        
        print(f"Generated: {output_path}")
    
    print("\nAll voiceovers generated successfully!")
    
except ImportError:
    print("Error: elevenlabs not installed. Installing...")
    os.system('pip install elevenlabs')
    print("Please run this script again after installation.")
    
except Exception as e:
    print(f"Error generating voiceover: {e}")
    print("\nFallback: Creating placeholder silence files...")
    
    for dialogue in dialogues:
        output_path = f"{VOICEOVER_DIR}/{dialogue['id']}.mp3"
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        silence_duration = 3 if dialogue['voice'] == 'male' else 5
        
        import subprocess
        cmd = f'ffmpeg -f lavfi -i anullsrc=r=44100:cl=stereo -t {silence_duration} -q:a 9 -acodec libmp3lame "{output_path}" -y'
        subprocess.run(cmd, shell=True, capture_output=True)
        
        print(f"Created silence placeholder: {output_path}")