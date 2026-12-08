# update_html.py
# creates the second Python file (B) for Advent of Code,
# updates the HTML file to include the second part
# extracts today's title and description and inserts them into the template


from datetime import datetime
import sys
from pathlib import Path
import requests
from requests.utils import cookiejar_from_dict
import re

from create_files import SESSION_COOKIE, HTML_URL, HTML_FILE, OUTPUT_FILE, get_year_day, get_html

if __name__ == "__main__":
    the_year, the_day = get_year_day(sys.argv)

    the_day = f'{int(the_day):02d}'  # make sure the_day has 2 digits
    path = Path(f'{the_year}/{the_day}')

    if path.exists():
        html_url = HTML_URL.format(int(the_year), int(the_day))

        title = ''  # make sure title is accessible outside with-block
        description = ''  # make sure description is accessible outside with-block

        # download today's description and input files
        html, _ = get_html(html_url)

        if html:
            # extract today's title from the first article
            art_match = re.search(r'<article.*?>(.*?)</article>', html, flags=re.DOTALL)
            if art_match:
                article = art_match.group(1)

                # extract title from article
                title_match = re.match(r'<h2>--- Day \d\d?: (.*?) ---</h2>', article)
                if title_match:
                    title = title_match.group(1)

            # get the description from the second article
            art_match = re.search(r'<article.*?>.*?--- Part Two ---(.*?)</article>', html, flags=re.DOTALL)
            if art_match:
                article = art_match.group(1)

                # extract description from article (it's the last paragraph)
                para_match = re.findall(r'<p>(.*?)</p>', article)
                if para_match:
                    description = para_match[-1]  # get the last paragraph in the article
                    description = re.sub(r'<.+?>', '', description, flags=re.DOTALL)  # remove any html tags

            # save html to a file only if description contains data (i.e. if there exists a second article in html)
            if description:
                html_file = HTML_FILE.format(the_year, the_day)
                print(f'(re-)creating html file {(path / html_file).absolute()}')
                with open(path / html_file, 'w', encoding='utf-8') as out_file:
                    out_file.write(html)

        # create file_B from template and replace placeholders (if part 2 article was found in html)
        if description:
            output_file = OUTPUT_FILE.format(str(the_year), the_day, 'B')
            file_A = OUTPUT_FILE.format(str(the_year), the_day, 'B')
            template = 'template_B.txt'

            print(f'creating output file {(path / output_file).absolute()}')
            # TODO: use string.Template and substitute
            with (open(template, 'r', encoding='utf-8') as in_file,
                  open(path / output_file, 'w', encoding='utf-8') as out_file):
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
                    if '<file_A>' in line:  # from <file_A> import
                        line = line.replace('<file_A>', file_A[:-3])  # cut '.py.

                    out_file.write(line)
        else:
            print(f'part 2 not found, please solve part 1 first')
    else:
        print(f'the folder {path} does not exist. please use create_files.py to create it')
