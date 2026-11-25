#!/usr/bin/env python3
"""
Comprehensive scraper for American Yawp textbook chapters
Scrapes from Introduction to Conclusion for each chapter
"""

import requests
from bs4 import BeautifulSoup, NavigableString
import time
import os
import re
from urllib.parse import urljoin, urlparse
from datetime import datetime

class AmericanYawpScraper:
    def __init__(self, delay=1, output_dir="output"):
        self.delay = delay
        self.output_dir = output_dir
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })

    def clean_text(self, text):
        """Clean and normalize text"""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove leading/trailing whitespace
        text = text.strip()
        return text

    def element_to_markdown(self, element):
        """Convert HTML element to markdown"""
        if element.name == 'h1':
            return f"# {self.clean_text(element.get_text())}\n\n"
        elif element.name == 'h2':
            return f"## {self.clean_text(element.get_text())}\n\n"
        elif element.name == 'h3':
            return f"### {self.clean_text(element.get_text())}\n\n"
        elif element.name == 'h4':
            return f"#### {self.clean_text(element.get_text())}\n\n"
        elif element.name == 'h5':
            return f"##### {self.clean_text(element.get_text())}\n\n"
        elif element.name == 'h6':
            return f"###### {self.clean_text(element.get_text())}\n\n"
        elif element.name == 'p':
            text = self.clean_text(element.get_text())
            if text:
                return f"{text}\n\n"
        elif element.name == 'blockquote':
            text = self.clean_text(element.get_text())
            if text:
                # Add > to each line
                lines = text.split('\n')
                quoted_lines = [f"> {line}" if line.strip() else ">" for line in lines]
                return '\n'.join(quoted_lines) + "\n\n"
        elif element.name in ['ul', 'ol']:
            return self.list_to_markdown(element)
        elif element.name == 'em':
            return f"*{self.clean_text(element.get_text())}*"
        elif element.name == 'strong':
            return f"**{self.clean_text(element.get_text())}**"

        return ""

    def list_to_markdown(self, list_element):
        """Convert ul/ol to markdown list"""
        markdown = ""
        items = list_element.find_all('li', recursive=False)

        for i, item in enumerate(items):
            text = self.clean_text(item.get_text())
            if text:
                if list_element.name == 'ul':
                    markdown += f"- {text}\n"
                else:  # ol
                    markdown += f"{i+1}. {text}\n"

        return markdown + "\n"

    def scrape_chapter_content(self, url):
        """Scrape content from Introduction to Conclusion"""
        print(f"Scraping: {url}")

        try:
            response = self.session.get(url)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')

            # Find the main content area
            entry_content = soup.find('div', class_='entry-content')
            if not entry_content:
                print(f"Could not find entry-content div for {url}")
                return None, []

            # Get proper chapter title (should be the second h1, not the first "THE AMERICAN YAWP")
            h1_tags = soup.find_all('h1')
            chapter_title = "Unknown Chapter"

            # Look for the actual chapter title (usually the second h1 or one that contains numbers/chapter info)
            for h1 in h1_tags:
                title_text = self.clean_text(h1.get_text())
                # Skip "THE AMERICAN YAWP" and look for actual chapter titles
                if title_text != "THE AMERICAN YAWP" and not title_text.startswith("I.") and not title_text.startswith("II."):
                    # This should be the chapter title like "1. Indigenous America"
                    chapter_title = title_text
                    break

            markdown_content = f"# {chapter_title}\n\n"

            # Find all h1 sections
            sections = entry_content.find_all('h1')

            # Track if we're in the content area (Introduction to Conclusion)
            in_content_area = False
            section_list = []  # Track sections for TOC

            for section in sections:
                section_title = self.clean_text(section.get_text())

                # Start capturing at Introduction
                if 'introduction' in section_title.lower():
                    in_content_area = True

                # Stop after Conclusion
                if 'conclusion' in section_title.lower():
                    # Include the conclusion section as H2
                    markdown_content += f"## {section_title}\n\n"
                    section_list.append(section_title)

                    # Get conclusion content
                    current = section.next_sibling
                    while current and (not hasattr(current, 'name') or current.name != 'h1'):
                        if hasattr(current, 'name') and current.name in ['p', 'h2', 'h3', 'h4', 'ul', 'ol', 'blockquote']:
                            # Shift heading levels down by 1 (h2->h3, h3->h4, etc.)
                            if current.name == 'h2':
                                markdown_content += f"### {self.clean_text(current.get_text())}\n\n"
                            elif current.name == 'h3':
                                markdown_content += f"#### {self.clean_text(current.get_text())}\n\n"
                            elif current.name == 'h4':
                                markdown_content += f"##### {self.clean_text(current.get_text())}\n\n"
                            else:
                                markdown_content += self.element_to_markdown(current)
                        current = current.next_sibling

                    break  # Stop after conclusion

                if in_content_area:
                    # Add section header as H2 instead of H1
                    markdown_content += f"## {section_title}\n\n"
                    section_list.append(section_title)

                    # Get content between this h1 and the next h1
                    current = section.next_sibling
                    while current and (not hasattr(current, 'name') or current.name != 'h1'):
                        if hasattr(current, 'name') and current.name in ['p', 'h2', 'h3', 'h4', 'ul', 'ol', 'blockquote']:
                            # Shift heading levels down by 1 (h2->h3, h3->h4, etc.)
                            if current.name == 'h2':
                                markdown_content += f"### {self.clean_text(current.get_text())}\n\n"
                            elif current.name == 'h3':
                                markdown_content += f"#### {self.clean_text(current.get_text())}\n\n"
                            elif current.name == 'h4':
                                markdown_content += f"##### {self.clean_text(current.get_text())}\n\n"
                            else:
                                markdown_content += self.element_to_markdown(current)
                        current = current.next_sibling

            return markdown_content, section_list

        except Exception as e:
            print(f"Error scraping {url}: {e}")
            return None, []

    def sanitize_filename(self, filename):
        """Sanitize filename by removing invalid characters"""
        # Remove or replace invalid characters
        filename = re.sub(r'[<>:"/\\|?*]', '', filename)
        filename = re.sub(r'\s+', '_', filename)  # Replace spaces with underscores
        return filename.strip('._')  # Remove leading/trailing dots and underscores

    def scrape_all_chapters(self, urls_file):
        """Scrape all chapters from the URLs file"""
        # Read URLs, ignoring comments (lines starting with #)
        with open(urls_file, 'r') as f:
            urls = [line.strip() for line in f if line.strip() and not line.strip().startswith('#')]

        print(f"Found {len(urls)} chapters to scrape")

        # Create timestamped output directory
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        run_dir = os.path.join(self.output_dir, f"scrape_{timestamp}")
        os.makedirs(run_dir, exist_ok=True)

        print(f"Output directory: {run_dir}")

        all_content = ""
        chapter_info = []

        for i, url in enumerate(urls, 1):
            print(f"\n--- Chapter {i}/{len(urls)} ---")

            content, sections = self.scrape_chapter_content(url)

            if content:
                # Extract chapter title from content for filename
                lines = content.split('\n')
                chapter_title = "Unknown_Chapter"
                for line in lines:
                    if line.startswith('# ') and line.strip() != '# ':
                        chapter_title = line[2:].strip()  # Remove '# ' prefix
                        break

                # Sanitize filename
                safe_filename = self.sanitize_filename(chapter_title)
                filename = os.path.join(run_dir, f"{safe_filename}.md")

                # Save individual chapter
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Saved: {filename}")

                # Store chapter info with sections
                chapter_info.append({
                    'number': i,
                    'title': chapter_title,
                    'filename': f"{safe_filename}.md",
                    'url': url,
                    'sections': sections
                })

                # Add to combined content
                all_content += content + "\n\n---\n\n"

            # Be respectful with delays
            if i < len(urls):
                time.sleep(self.delay)

        # Build table of contents for combined file
        toc = "# Table of Contents\n\n"
        toc += f"*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n"

        for chapter in chapter_info:
            toc += f"## {chapter['title']}\n"
            for section in chapter['sections']:
                toc += f"  - {section}\n"
            toc += "\n"

        toc += "---\n\n"

        # Save combined file with TOC at the beginning
        combined_filename = os.path.join(run_dir, 'all_chapters_combined.md')
        with open(combined_filename, 'w', encoding='utf-8') as f:
            f.write(toc)
            f.write(all_content)

        # Save chapter index
        index_filename = os.path.join(run_dir, 'chapter_index.md')
        with open(index_filename, 'w', encoding='utf-8') as f:
            f.write("# Chapter Index\n\n")
            f.write(f"Scraped on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            for chapter in chapter_info:
                f.write(f"## Chapter {chapter['number']}: {chapter['title']}\n")
                f.write(f"- File: `{chapter['filename']}`\n")
                f.write(f"- URL: {chapter['url']}\n\n")

        print(f"\nAll chapters scraped!")
        print(f"Individual files saved in '{run_dir}' directory")
        print(f"Combined file: {combined_filename}")
        print(f"Chapter index: {index_filename}")

        return run_dir

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='Scrape American Yawp textbook chapters')
    parser.add_argument('--urls', default='sites.txt', help='File containing URLs to scrape')
    parser.add_argument('--output', default='output', help='Output directory for scraped content')
    parser.add_argument('--delay', type=int, default=2, help='Delay between requests in seconds')

    args = parser.parse_args()

    # Create output directory if it doesn't exist
    os.makedirs(args.output, exist_ok=True)

    scraper = AmericanYawpScraper(delay=args.delay, output_dir=args.output)
    run_dir = scraper.scrape_all_chapters(args.urls)

    print(f"\nScraping completed successfully!")
    print(f"Results saved in: {run_dir}")
