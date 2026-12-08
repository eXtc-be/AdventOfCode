# create_files.py
# creates today's subfolder and the first Python file (A) for Advent of Code,
# downloads the input file and HTML and saves them
# extracts today's title and description and inserts them into the template


from datetime import datetime
import sys
from pathlib import Path
import requests
from requests.utils import cookiejar_from_dict
from shutil import rmtree
import re

OVERWRITE = '{} already exists! Are you sure you want to overwrite it (y/N)? '
SESSION_COOKIE = 'session_cookie'
HTML_URL = 'https://adventofcode.com/{}/day/{}'
HTML_FILE = '{}_{}.html'
INPUT_URL = 'https://adventofcode.com/{}/day/{}/input'
INPUT_FILE = 'input_{}_{}'
OUTPUT_FILE = 'aoc_{}_{}_{}_1.py'

if __name__ == "__main__":
    the_year = None
    the_day = None

    current_year = str(datetime.now().year)
    current_day = str(datetime.now().day)

    if len(sys.argv) > 1 and sys.argv[1].isdigit() and len(sys.argv[1]) in (2, 4):
        the_year = ('' if len(sys.argv[1]) == 4 else '20') + sys.argv[1]
        if not (2015 <= int(the_year) <= int(current_year)):
            the_year = current_year

    if not the_year:
        while True:
            input_year = input(f'Year number? [{current_year}] ')
            if input_year.strip() == '':
                the_year = current_year
                break
            if input_year.isdigit() and len(input_year) in (2, 4):
                input_year = ('' if len(input_year) == 4 else '20') + input_year
                if 2015 <= int(input_year) <= int(current_year):
                    the_year = input_year
                    break

    max_days = 12 if int(the_year) >= 2025 else 25
    default_day = None

    if the_year == current_year:
        default_day = current_day
    else:
        default_day = int(sorted(Path(the_year).glob('*/'))[-1].name)
        # folders = Path(the_year).glob('*/')
        # default_day = int(sorted(folders)[-1].name)
        default_day = str(default_day + (1 if default_day < max_days else 0))

    if len(sys.argv) > 2:
        if sys.argv[2].isdigit() and 0 < len(sys.argv[2]) <= 2 and 1 <= int(sys.argv[2]) <= max_days:
            the_day = sys.argv[2]

    if not the_day:
        while True:
            input_day = input(f'Day number? [{default_day}] ')
            if input_day.strip() == '':
                the_day = default_day
                break
            if input_day.isdigit() and 0 < len(input_day) <= 2 and 1 <= int(input_day) <= 12:
                the_day = input_day
                break

    # create folder name and Path
    the_day = f'{int(the_day):02d}'  # make sure the_day has 2 digits
    path = Path(f'{the_year}/{the_day}')

    # check for existing folder and ask permission to delete/overwrite
    write = False
    if path.exists():
        if input(OVERWRITE.format(path)).lower().startswith('y'):
            write = True
            print(f'removing folder {path.absolute()} and all of its contents')
            rmtree(path)
    else:
        write = True


    if write:
        # create folder
        path.mkdir(parents=True, exist_ok=True)

        # open the cookie file and store its contents in a variable for later use
        with open(SESSION_COOKIE, 'r', encoding='utf-8') as cookie_file:
            cookie_data = cookie_file.read().strip()  # read session cookie data from file
            session_cookie = cookiejar_from_dict({'session': cookie_data})  # turn it into a cookie jar for use in session

        input_url = INPUT_URL.format(int(the_year), int(the_day))
        html_url = HTML_URL.format(int(the_year), int(the_day))

        title = ''  # make sure title is accessible outside with-block
        description = ''  # make sure description is accessible outside with-block

        # download today's description and input files
        with requests.Session() as session:  # create session object
            session.cookies.update(session_cookie)  # set session cookie to 'authenticate'

            print(f'downloading description from {html_url}')
            response = session.get(html_url)  # get the data from the remote server
            if response.status_code == 200:
                html = response.text
                html = re.sub(r'<!--.*?-->', '', html, flags=re.DOTALL)  # remove html comments
                html = re.sub(r'<script>.*?</script>', '', html, flags=re.DOTALL)  # remove JavaScript

                # extract today's title and description
                # first get everything between <article> and </article>
                art_match = re.search(r'<article.*?>(.*?)</article>', html, flags=re.DOTALL)
                if art_match:
                    article = art_match.group(1)

                    # extract title from article
                    title_match = re.match(r'<h2>--- Day \d\d?: (.*?) ---</h2>', article)
                    if title_match:
                        title = title_match.group(1)

                    # extract description from article (it's the last paragraph)
                    para_match = re.findall(r'<p>(.*?)</p>', article)
                    if para_match:
                        description = para_match[-1]  # get the last paragraph in the article
                        description = re.sub(r'<.+?>', '', description, flags=re.DOTALL)  # remove any html tags

                # save html to a file
                html_file = HTML_FILE.format(the_year, the_day)
                print(f'creating html file {(path / html_file).absolute()}')
                with open(path / html_file, 'w', encoding='utf-8') as out_file:
                    out_file.write(html)
            else:
                print(f'SOMETHING WENT WRONG, REMOTE SERVER RETURNED STATUS {response.status_code}')
                # exit()

            print(f'downloading input file from {input_url}')
            response = session.get(input_url)  # get the data from the remote server
            if response.status_code == 200:
                input_file = INPUT_FILE.format(the_year, the_day)
                print(f'creating input file {(path / input_file).absolute()}')
                with open(path / input_file, 'w', encoding='utf-8') as out_file:
                    out_file.write(response.text)
            else:
                print(f'SOMETHING WENT WRONG, REMOTE SERVER RETURNED STATUS {response.status_code}')

        # create file_A from template and replace placeholders
        output_file = OUTPUT_FILE.format(str(the_year), the_day, 'A')
        template = 'template_A.txt'

        print(f'creating output file {(path / output_file).absolute()}')
        # TODO: use string.Template and substitute
        with open(template, 'r', encoding='utf-8') as in_file, open(path / output_file, 'w', encoding='utf-8') as out_file:
            for line in in_file:
                if '<filename>' in line:
                    line = line.replace('<filename>', output_file)
                if '<day>' in line:
                    line = line.replace('<day>', str(int(the_day)))
                if '<title>' in line:
                    line = line.replace('<title>', title)
                if '<description>' in line:
                    line = line.replace('<description>', description)
                if '<url>' in line:
                    line = line.replace('<url>', html_url)
                if '<year>' in line:
                    line = line.replace('<year>', str(the_year))
                if '<0_day>' in line:
                    line = line.replace('<0_day>', the_day)

                out_file.write(line)
