# -*- coding: utf-8 -*-
import os
from azure.cognitiveservices.speech import AudioDataStream, SpeechConfig, SpeechSynthesizer, SpeechSynthesisOutputFormat, ResultReason, CancellationReason, audio
from azure.cognitiveservices.speech.audio import AudioOutputConfig

# ログのライブラリ
import logging
from logging import getLogger, StreamHandler, Formatter

def CallAPI(ssml):
    # Log設定
    print("MainLog.CallAPI")
    logger = getLogger("MainLog").getChild("CallAPI")

    # 引数確認
    print(ssml)
    print('CallAPI-150:')
    logger.info(ssml)
    logger.info('CallAPI-150:')

    # ★★★ VALID for TEST/DEBUG ★★★
    # SubscriptionKey = 'b19413ed5df04625958b0ddec9da8145' # サブスクリプション キー
    # ServiceRegion = 'japaneast' # リージョン
    # speech_config = SpeechConfig(subscription=SubscriptionKey, region=ServiceRegion)
    # ★★★ VALID for PROD ★★★#
    speech_config = SpeechConfig(subscription=os.environ.get('AZURE_SPEECH_KEY'), region=os.environ.get('AZURE_SPEECH_REGION'))    
    speech_config.set_speech_synthesis_output_format(SpeechSynthesisOutputFormat.Audio16Khz32KBitRateMonoMp3)
    # file_config = AudioOutputConfig(use_default_speaker=True)
    file_config = AudioOutputConfig(filename='tmp.mp3')
    speech_synthesizer = SpeechSynthesizer(speech_config=speech_config, audio_config=file_config)
    
    result = speech_synthesizer.speak_ssml_async(ssml).get()
    # Checks result.
    if result.reason == ResultReason.SynthesizingAudioCompleted:
        # print("Speech synthesized to speaker for text [{}]".format(ssml))
        print("Success to generate speech")
        logger.info('Success to generate speech')
    elif result.reason == ResultReason.Canceled:
        cancellation_details = result.cancellation_details
        print("Speech synthesis canceled: {}".format(cancellation_details.reason))
        logger.warn("Speech synthesis canceled: {}".format(cancellation_details.reason))
        if cancellation_details.reason == CancellationReason.Error:
            if cancellation_details.error_details:
                print("Error details: {}".format(cancellation_details.error_details))
                logger.error("Error details: {}".format(cancellation_details.error_details))
        print("Did you update the subscription info?")
        logger.warn("Did you update the subscription info?")
    
    return result.audio_data


def CallAPILight(text, neuralvoiceEn):
    # Log設定
    logger = getLogger("MainLog").getChild("CallAPILight")
    print("MainLog.CallAPILight")

    # 引数確認
    print(text, neuralvoiceEn)
    print('CallAPILight-150:')
    logger.info(text, neuralvoiceEn)
    logger.info('CallAPILight-150:')

    # ★★★ VALID for TEST/DEBUG ★★★
    # SubscriptionKey = 'b19413ed5df04625958b0ddec9da8145' # サブスクリプション キー
    # ServiceRegion = 'japaneast' # リージョン
    # speech_config = SpeechConfig(subscription=SubscriptionKey, region=ServiceRegion)
    # ★★★ VALID for PROD ★★★#
    speech_config = SpeechConfig(subscription=os.environ.get('AZURE_SPEECH_KEY'), region=os.environ.get('AZURE_SPEECH_REGION'))
    audio_config = audio.AudioOutputConfig(use_default_speaker=True)
    speech_config.speech_synthesis_voice_name=neuralvoiceEn
    speech_synthesizer = SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)
    speech_synthesis_result = speech_synthesizer.speak_text_async(text).get()
    if speech_synthesis_result.reason == ResultReason.SynthesizingAudioCompleted:
        print("Speech synthesized for text [{}]".format(text))
        logger.info("Speech synthesized for text [{}]".format(text))
    elif speech_synthesis_result.reason == ResultReason.Canceled:
        cancellation_details = speech_synthesis_result.cancellation_details
        print("Speech synthesis canceled: {}".format(cancellation_details.reason))
        logger.warn("Speech synthesis canceled: {}".format(cancellation_details.reason))
        if cancellation_details.reason == CancellationReason.Error:
            if cancellation_details.error_details:
                print("Error details: {}".format(cancellation_details.error_details))
                logger.error("Error details: {}".format(cancellation_details.error_details))
                print("Did you set the speech resource key and region values?")
                logger.error("Did you set the speech resource key and region values?")

    print('CallAPILight-250:')
    print(speech_synthesis_result.audio_duration)
    logger.info('CallAPILight-250:')
    logger.info(speech_synthesis_result.audio_duration)
    return speech_synthesis_result.audio_duration




if __name__ == '__main__':
    #デバッグ用 --ここから--
    ssml ='''
<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
	<voice name="ja-JP-NaokiNeural">
		<s>ある程度ビジネスが成熟していないと適さない</s>
		<break time="3000ms"/>
	</voice>
	<voice name="en-US-GuyNeural">
		<s>it is not appropriate unless the business is mature to some extent</s>
	</voice>

	<voice name="ja-JP-NaokiNeural">
		<s>あなた達とはこれまで通り業務委託という形で関わることは可能ですか？</s>
		<break time="3500ms"/>
	</voice>
	<voice name="en-US-GuyNeural">
		<s>Is it possible to continue to work with you guys in the form of outsourcing?</s>
	</voice>

	<voice name="ja-JP-NaokiNeural">
		<s>NAT Gatewayはプライベートサブネットとパブリックサブネットのどちらに紐づけますか？</s>
		<break time="3800ms"/>
	</voice>
	<voice name="en-US-GuyNeural">
		<s>Should NAT Gateway attach to whether private subnet or public subnet?</s>
	</voice>
</speak>
    '''
    CallAPI(ssml)

    # text = "Is it possible to continue to work with you guys in the form of outsourcing?"
    # neuralvoiceEn = "en-US-AndrewNeural"
    # CallAPILight(text, neuralvoiceEn)
    #デバッグ用 --ここまで--

