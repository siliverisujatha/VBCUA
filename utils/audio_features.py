import librosa

def extract_audio_features(audio_path):
    # Load audio
    y, sr = librosa.load(audio_path, sr=None)

    # Duration
    duration = librosa.get_duration(y=y, sr=sr)

    # RMS Energy (Loudness)
    rms = librosa.feature.rms(y=y)[0].mean()

    # Zero Crossing Rate
    zcr = librosa.feature.zero_crossing_rate(y)[0].mean()

    return {
        "duration": duration,
        "rms": rms,
        "zcr": zcr
    }