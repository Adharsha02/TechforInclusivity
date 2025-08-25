import gradio as gr
import assemblyai as aai
from deep_translator import GoogleTranslator
from gtts import gTTS
import uuid
from pathlib import Path


def voice_to_voice(input_lang, audio_file):
    # Transcribe audio
    transcription_response = audio_transcription(audio_file, input_lang)

    if transcription_response.status == aai.TranscriptStatus.error:
        raise gr.Error(transcription_response.error)
    else:
        text = transcription_response.text

    # Translate to Tamil, Malayalam, and Telugu
    ta_translation, ml_translation, te_translation = text_translation(text)

    # Convert text to speech
    ta_audio_path = text_to_speech(ta_translation, "ta")
    ml_audio_path = text_to_speech(ml_translation, "ml")
    te_audio_path = text_to_speech(te_translation, "te")

    return text, ta_translation, ml_translation, te_translation, ta_audio_path, ml_audio_path, te_audio_path


def audio_transcription(audio_file, input_lang):
    aai.settings.api_key = "f146087699ad4f318732c24c0539ee24"

    transcriber = aai.Transcriber()
    transcription = transcriber.transcribe(audio_file)

    return transcription


def text_translation(text):
    ta_text = GoogleTranslator(source="auto", target="ta").translate(text)  # Tamil
    ml_text = GoogleTranslator(source="auto", target="ml").translate(text)  # Malayalam
    te_text = GoogleTranslator(source="auto", target="te").translate(text)  # Telugu

    return ta_text, ml_text, te_text


def text_to_speech(text, lang):
    tts = gTTS(text=text, lang=lang)
    save_file_path = f"{uuid.uuid4()}.mp3"
    tts.save(save_file_path)
    print(f"{save_file_path}: A new audio file was saved successfully!")
    return save_file_path


# Dropdown for selecting input language
input_lang_dropdown = gr.Dropdown(
    choices=["en", "hi", "ta", "ml", "te", "kn", "mr", "bn", "gu", "pa"],
    label="Select Input Language",
    value="en"
)

audio_input = gr.Audio(sources=["microphone"], type="filepath")

demo = gr.Interface(
    fn=voice_to_voice,
    inputs=[input_lang_dropdown, audio_input],
    outputs=[
        gr.Textbox(label="Transcribed Text"),
        gr.Textbox(label="Tamil Translation"),
        gr.Textbox(label="Malayalam Translation"),
        gr.Textbox(label="Telugu Translation"),
        gr.Audio(label="Tamil Audio"),
        gr.Audio(label="Malayalam Audio"),
        gr.Audio(label="Telugu Audio")
    ]
)

if __name__ == "__main__":
    demo.launch()
