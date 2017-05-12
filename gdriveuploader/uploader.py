
import os
import httplib2
import sys
from apiclient import discovery
from oauth2client import file, client, tools
from os import listdir
from os.path import isfile, join


try:
    import argparse
    flags = argparse.ArgumentParser(parents=[tools.argparser]).parse_args()
except ImportError:
    flags = None

# If modifying these scopes, delete your previously saved credentials
# at ~/.credentials/drive-python-quickstart.json
SCOPES = 'https://www.googleapis.com/auth/drive.file'
#SCOPES = 'https://www.googleapis.com/auth/drive.metadata.readonly'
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
        credentials = tools.run_flow(flow, store, flags)
        print('Storing credentials to ' + credential_path)
    return credentials


def upload_files(files, delete_on_success=False):
    parent_folder_id = '0B6p1BAAz_2ngRVhONVE1aV9pbkE'
    creds = get_credentials()
    http = creds.authorize(httplib2.Http())
    service = discovery.build('drive', 'v3', http=http)

    for filename, mime_type in files:
        metadata = {'name' : filename}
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


def get_metadata():
    """Shows basic usage of the Google Drive API.

    Creates a Google Drive API service object and outputs the names and IDs
    for up to 10 files.
    """
    credentials = get_credentials()
    http = credentials.authorize(httplib2.Http())
    service = discovery.build('drive', 'v3', http=http)

    results = service.files().list(
        pageSize=10,fields="nextPageToken, files(id, name)").execute()
    items = results.get('files', [])
    if not items:
        print('No files found.')
    else:
        print('Files:')
        for item in items:
            print('{0} ({1})'.format(item['name'], item['id']))

def main():
    if len(sys.argv) > 1:
        upload_root_path = sys.args[1]
    else:
        upload_root_path = "C:\\RaspberryPi\\"

    #get_metadata()
    check_files(upload_root_path)

if __name__ == '__main__':
    main()

