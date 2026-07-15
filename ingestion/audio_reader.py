from faster_whisper import WhisperModel

model=WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

def extract_audio(path):
    segments, info=model.transcribe(path)

    text=""

    for segment in segments:
        text+=segment.text+" "
    
    return text.strip()

if __name__=="__main__":
    extracted_text=extract_audio("../data/harvard.wav")
    print(extracted_text)