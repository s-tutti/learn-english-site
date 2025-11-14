# -*- coding: utf-8 -*-
import datetime, os, random, time
from datetime import timedelta
import CallText2SpeechAzure, GetMasterData
import MySQLdb
import mutagen
from mutagen.easyid3 import EasyID3

from logging import Formatter, getLogger, FileHandler, INFO
# ログレベル
    #DEBUG   おもに問題を診断するときにのみ関心があるような、詳細な情報。
    #INFO    想定された通りのことが起こったことの確認。
    #WARNING 想定外のことが起こった、または問題が近く起こりそうである (例えば、'disk space low') ことの表示。
    #ERROR   より重大な問題により、ソフトウェアがある機能を実行できないこと。
    #CRITICAL   プログラム自体が実行を続けられないことを表す、重大なエラー。

def mainPatternPractice(data):
    # ---------------------------------------- Log設定 ----------------------------------------
    # loggerオブジェクトの宣言
    #logger = getLogger(__name__)
    logger = getLogger('MainLog')

    # loggerのログレベル設定(ハンドラに渡すエラーメッセージのレベル)
    logger.setLevel(INFO)

    # handlerの生成
    #handler = FileHandler('main.log')
    print('print-num-main-1')
    handler = FileHandler('main.log')
    print('print-num-main-2')

    # handlerのログレベル設定(ハンドラが出力するエラーメッセージのレベル)
    handler.setLevel(INFO)

    print('print-num-main-3')

    # ログ出力フォーマット設定
    handler_format = Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(handler_format)

    print('print-num-main-4')

    # loggerにhandlerをセット
    logger.addHandler(handler)
    logger.propagate = False

    print('print-num-main-5')

    # ---------------------------------------- DB接続 ----------------------------------------
    # Establish a database connection
    db = MySQLdb.connect(host="db",    # your host, usually localhost
                        user="root",         # your username
                        passwd=os.environ.get('MYSQL_ROOT_PASSWORD'),
                        # passwd="password",  # your password
                        db="learn_english")        # name of the data base

    # Create a Cursor object to execute queries.
    cur = db.cursor()


    # ---------------------------------------- 変数設定 ----------------------------------------

    neuralvoiceJa = 'ja-JP-NaokiNeural'

    title = data['title'].strip()
    wholetext = data['description'].strip()

    if data['randomSpeaker']:
        print('mainPtp-300')
        speakers_data = GetMasterData.GetT2SVoices('en')
        # for i in speakers_data:
        #     print(f'speakers_data-100 i[0]:{i[0]}, i[1]:{i[1]}')
        neuralvoiceEn = random.choice(speakers_data)[0]
        print(f'neuralvoiceEn: {neuralvoiceEn}')
    else:
        print('mainPtp-350')
        neuralvoiceEn = data['selectedSpeaker']
        print(f'neuralvoiceEn: {neuralvoiceEn}')


    # Insert a new row to sentences_lang_2 table
    print(f'--FOREACH 100--')
    sentences = []
    for line in wholetext.split('\n'):
    # for line in data['description'].split('\n'):
        text_lang1, text_lang2 = line.split('\t')
        sentences.append([text_lang1, text_lang2])

    print(f'sentences-100:{sentences}')

    sql_query = "INSERT INTO sentences_lang_2 (lang_id_1, sentence_1, lang_id_2, sentence_2) values (%s, %s, %s, %s)"
    for i in sentences:
        print(f'sentences-150 i[0]:{i[0]}, i[1]:{i[1]}')
        cur.execute(sql_query, ('ja', i[0], 'en', i[1]))
        db.commit()


    print(f'--FOREACH 200--')
    tracknumber = 1
    for i in sentences:
        print(i)
        print(i[1])

        # 実行ID(exec_id)を生成
        execId = datetime.datetime.now().strftime('%Y%m%d%H%M%S')

        # Insert a new row to execution table
        sql_query = "INSERT INTO execution (exec_id, exec_kind, exec_status, text_title, text_whole, text2speech_generator, speaker_ja, speaker_en) values (%s, %s, %s, %s, %s, %s, %s, %s)"
        cur.execute(sql_query, (execId, 'ptp', 'InProgress', title, wholetext, 'Azure', neuralvoiceJa, neuralvoiceEn))
        db.commit()

        time_delta = CallText2SpeechAzure.CallAPILight(i[1], neuralvoiceEn)
        print(f'time_delta:{time_delta}')

        millisec = int(time_delta.total_seconds() * 1000)
        print(f'millisec:{millisec}')

        i.append(millisec)

        print(f'--ssml 300--')
        ssml = '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">\n'
        ssml += '\t<voice name="{}">\n'.format(neuralvoiceJa)
        ssml += '\t\t<s>{}</s>\n'.format(i[0])
        ssml += '\t\t<break time="{}ms"/>\n'.format(i[2])
        ssml += '\t</voice>\n'
        ssml += '\t<voice name="{}">\n'.format(neuralvoiceEn)
        ssml += '\t\t<s>{}</s>\n'.format(i[1])
        ssml += '\t</voice>\n\n'
        ssml += '</speak>'

        print(ssml)

        print(f'sentences-200:{sentences}')

        CallText2SpeechAzure.CallAPI(ssml)
        # speech_result_Audio_data = CallText2SpeechAzure.CallAPI(ssml)
        # with open('tmp.mp3', 'wb') as binary_file:
        #     binary_file.write(speech_result_Audio_data)
        #     print(f'sentences-300')

        # Update mp3 Metadata
        tags = mutagen.File('tmp.mp3', easy=True)
        tags['tracknumber'] = str(tracknumber)
        tracknumber += 1
        tags['title'] = i[1]
        tags['album'] = title
        tags.save('tmp.mp3')
        changed = EasyID3('tmp.mp3')
        print(changed)
        

        # DBへ書き込み ssml,mp3を登録・ステータス更新を登録
        with open('tmp.mp3', 'rb') as binary_file:
            sql_query = "UPDATE execution SET exec_status = 'Complete', ssml = %s, deliverable = %s WHERE exec_id = %s"
            cur.execute(sql_query, (ssml, binary_file.read(), execId))
            db.commit()
        # sql_query = "UPDATE execution SET exec_status = 'Complete', ssml = %s, deliverable = %s WHERE exec_id = %s"
        # cur.execute(sql_query, (ssml, speech_result_Audio_data, execId))
        # db.commit()
            
        time.sleep(1)


    # Close the connection
    db.close()
    



if __name__ == '__main__':
    #デバッグ用 --ここから--
    # data = {'title': 'あ', 'description': 'ある程度ビジネスが成熟していないと適さない\tit is not appropriate unless the business is mature to some extent\nあなた達とはこれまで通り業務委託という形で関わることは可能ですか？\tIs it possible to continue to work with you guys in the form of outsourcing?', 'pageCode': 'ptp', 'randomSpeaker': True, 'selectedSpeaker': ''}
    # data = {'title': 'あ', 'description': 'ある程度ビジネスが成熟していないと適さない\tit is not appropriate unless the business is mature to some extent\nあなた達とはこれまで通り業務委託という形で関わることは可能ですか？\tIs it possible to continue to work with you guys in the form of outsourcing?\n\n\n', 'pageCode': 'ptp', 'randomSpeaker': True, 'selectedSpeaker': ''}
    # data = {'title': 'あ', 'description': 'ある程度ビジネスが成熟していないと適さない\tit is not appropriate unless the business is mature to some extent\nあなた達とはこれまで通り業務委託という形で関わることは可能ですか？\tIs it possible to continue to work with you guys in the form of outsourcing?\n\n\n', 'pageCode': 'ptp', 'randomSpeaker': False, 'selectedSpeaker': 'en-US-GuyNeural'}
    data = {"title":"test","description":"ある程度ビジネスが成熟していないと適さない\tit is not appropriate unless the business is mature to some extent\nあなた達とはこれまで通り業務委託という形で関わることは可能ですか？\tIs it possible to continue to work with you guys in the form of outsourcing?\nNAT Gatewayはプライベートサブネットとパブリックサブネットのどちらに紐づけますか？\tShould NAT Gateway attach to whether private subnet or public subnet?","pageCode":"ptp","randomSpeaker":False,"selectedSpeaker":"en-US-AndrewNeural"}
    print(type(data))

    mainPatternPractice(data)
    #デバッグ用 --ここまで--

