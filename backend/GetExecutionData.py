import os,MySQLdb

def GetExecutionData():
    # ---------------------------------------- DB接続 ----------------------------------------
    # Establish a database connection
    db = MySQLdb.connect(host="db",    # your host, usually localhost
                        user="root",         # your username
                        passwd=os.environ.get('MYSQL_ROOT_PASSWORD'),
                        # passwd="password",  # your password
                        db="learn_english")        # name of the data base

    # Create a Cursor object to execute queries.
    cur = db.cursor()
    print('GetExecutionData-100:')

    cur.execute(f"""SELECT exec_id, exec_kind, exec_status, text_title, CONCAT(left(text_whole, 20), '...'), text2speech_generator, speaker_ja, speaker_en, 'Download', create_datetime, update_datetime from execution ORDER BY create_datetime DESC""")
    # cur.execute(f"""SELECT exec_id, exec_kind, exec_status, text_title, CONCAT(left(text_whole, 20), '...'), text2speech_generator, speaker_ja, speaker_en, deliverable, create_datetime, update_datetime from execution""")
    print('GetExecutionData-200:')

    data = cur.fetchall()
    print('GetExecutionData-300:')
    cur.close()
    db.close()

    print('GetExecutionData-400:')
    print(data)
    return data


def GetObjectData(execId):
    # Establish a database connection
    db = MySQLdb.connect(host="db",    # your host, usually localhost
                        user="root",         # your username
                        passwd=os.environ.get('MYSQL_ROOT_PASSWORD'),
                        # passwd="password",  # your password
                        db="learn_english")        # name of the data base

    # Create a Cursor object to execute queries.
    cur = db.cursor()

    cur.execute(f"""SELECT deliverable FROM execution where exec_id = '{execId}'""")
    print('GetObjectData-100:')

    result = cur.fetchone()
    print('GetObjectData-200:')
    cur.close()
    db.close()

    if result:
        print(f"Result is obtained!")
        tmp_output = 'tmp.mp3'

        # Write the binary data to the local MP3 file
        with open(tmp_output, 'wb') as mp3_file:
            # resultはタプル型で、1つ目の要素(result[0])にバイナリデータが入っている
            mp3_file.write(result[0])
        print(os.path.getsize(f'./{tmp_output}'))

        return result[0]
    else:
        print("No result found.")
        return "No result found."

    

if __name__ == '__main__':
    #デバッグ用 --ここから--
    # GetExecutionData()

    execId = '20231128085029'
    GetObjectData(execId)

    #デバッグ用 --ここまで--
