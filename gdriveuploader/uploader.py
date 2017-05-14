
import os
import httplib2
import sys
from apiclient import discovery
from oauth2client import file, client, tools
from os import listdir
from os.path import isfile, join

import argparse

parser = argparse.ArgumentParser(parents=[tools.argparser])
parser .add_argument('-s', action="store", dest="source_folder")
parsed_args = parser.parse_args()

SCOPES = 'https://www.googleapis.com/auth/drive.file'
CLIENT_SECRET_FILE = 'client_secret.json'
APPLICATION_NAME = 'PiFileUploader1'

def get_credentials():
    """Gets valid user credentials from storage.

    If nothing has been stored, or if the stored credentials are invalid,
    the OAuth2 flow is completed to obtain the new credentials.

    Returns:
        Credentials, the obtained credential.
    """
    home_dir = os.path.expanduser('~')
    credential_dir = os.path.join(home_dir, '.credentials')
    if not os.path.exists(credential_dir):
        os.makedirs(credential_dir)
    credential_path = os.path.join(credential_dir,
                                   'drive-python-pifileuploader1.json')

    store = file.Storage(credential_path)
    credentials = store.get()
    if not credentials or credentials.invalid:
        flow = client.flow_from_clientsecrets(CLIENT_SECRET_FILE, SCOPES)
        flow.user_agent = APPLICATION_NAME
        credentials = tools.run_flow(flow, store, parsed_args)
        print('Storing credentials to ' + credential_path)
    return credentials


def upload_files(files, delete_on_success=False):
    parent_folder_id = '0B6p1BAAz_2ngRVhONVE1aV9pbkE'
    creds = get_credentials()
    http = creds.authorize(httplib2.Http())
    service = discovery.build('drive', 'v3', http=http)

    for filename, mime_type in files:
        metadata = {'name' : os.path.split(filename)[-1]}
        metadata['parents'] = [parent_folder_id]

        if mime_type:
            metadata['mimeType'] = mime_type

        res = service.files().create(body=metadata, media_body=filename).execute()
        if res:
            print('Uploaded "%s"' % filename)
            if delete_on_success:
                os.remove(filename)


def check_files(rootpath):
    files = [(join(rootpath, f), None) for f in listdir(rootpath) if isfile(join(rootpath, f))]
    upload_files(files, True)

def main():
    if len(sys.argv) > 1:
        upload_root_path = parsed_args.source_folder
    else:
        upload_root_path = ""

    #get_metadata()
    check_files(upload_root_path)

if __name__ == '__main__':
    main()

