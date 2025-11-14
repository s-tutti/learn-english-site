import os,MySQLdb


def GetT2SVoices(lang):
    # ---------------------------------------- DB接続 ----------------------------------------
    # Establish a database connection
    db = MySQLdb.connect(host="db",    # your host, usually localhost
                        user="root",         # your username
                        passwd=os.environ.get('MYSQL_ROOT_PASSWORD'),
                        # passwd="password",  # your password
                        db="learn_english")        # name of the data base

    # Create a Cursor object to execute queries.
    cur = db.cursor()
    print('GetT2SVoices-100:')

    cur.execute(f"""SELECT voice_name, lang_id, locale, lang_name, attribute FROM m_t2s_voices WHERE lang_id = '{lang}' ORDER BY disp_prio""")
    print('GetT2SVoices-200:')

    data = cur.fetchall()
    print('GetT2SVoices-300:')
    cur.close()
    db.close()

    print('GetT2SVoices-400:')
    print(data)
    return data


if __name__ == '__main__':
    #デバッグ用 --ここから--
    GetT2SVoices('en')
    #デバッグ用 --ここまで--
