import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import ttk
import csv
import webbrowser
import logging
import os


# logs folder exists
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/scraper.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


NEWS_SOURCES = {
    "CNN": "https://edition.cnn.com",
    "Dawn": "https://www.dawn.com",
    "Geo News": "https://www.geo.tv",
    "ARY News": "https://arynews.tv",
    "Al Jazeera": "https://www.aljazeera.com"
}


# Shorten long headlines
def shorten(text, length=70):
    if len(text) > length:
        return text[:length] + "..."
    return text


# Opening article in browser
def open_article(event):
    selected = tree.selection()
    if selected:
        item = tree.item(selected[0])
        url = item["values"][1]
        webbrowser.open(url)
        logging.info(f"Opened article: {url}")


# Scrape News
def scrape_news():
    status_label.config(text="Searching headlines...")
    root.update()

    source = source_var.get()
    url = NEWS_SOURCES[source]
    keyword = keyword_entry.get().lower()
    seen_titles = set()

    logging.info(f"Started scraping from {source}")

    
    for row in tree.get_children():
        tree.delete(row)

    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        for item in soup.find_all("a"):
            title = item.get_text(strip=True)
            link = item.get("href")

            # Skip invalid links
            if not title or not link or link.startswith("#"):
                continue

            # EXAMPLE (Make /news/... -> full URL)
            if link.startswith("/"):
                base_url = url.split("//")[0] + "//" + url.split("//")[1].split("/")[0]
                link = base_url + link

            if keyword and keyword not in title.lower():
                continue

            if title in seen_titles:
                continue

            seen_titles.add(title)
            tree.insert("", "end", values=(shorten(title), link))

            if len(seen_titles) == 20:     # To Limit Results , Just for the project
                break

        if not seen_titles:
            status_label.config(text="No valid headlines found.")
            logging.warning(f"No headlines found for {source}")
        else:
            status_label.config(text=f"Scraped {len(seen_titles)} headlines!")
            logging.info(f"Scraped {len(seen_titles)} headlines from {source}")

    except Exception as e:
        status_label.config(text="Error fetching headlines")
        logging.error(f"Error scraping {source}: {str(e)}")

# Save CSV
def save_csv():
    with open("data/headlines.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "URL"])
        for row in tree.get_children():
            writer.writerow(tree.item(row)["values"])
    status_label.config(text="Saved to CSV")
    logging.info("Saved headlines to data/headlines.csv")


# Refresh Table & Fields
def refresh():
    for row in tree.get_children():
        tree.delete(row)
    keyword_entry.delete(0, tk.END)
    status_label.config(text="Table cleared. Ready!")
    logging.info("Table and keyword field cleared by user")


# GUI Window
root = tk.Tk()
root.title("News Headlines Scraper")
root.configure(bg="#1E1E2F")
root.state("zoomed")  # Open maximized


# Header Pane
header_frame = tk.Frame(root, bg="#4CAF50", padx=10, pady=10)
header_frame.pack(fill="x")
title = tk.Label(header_frame, text="News Headlines Scraper",
                 font=("Arial", 28, "bold"), bg="#4CAF50", fg="white")
title.pack()


# Source 
source_frame = tk.Frame(root, bg="#1E1E2F")
source_frame.pack(pady=5)
tk.Label(source_frame, text="Select Source:", bg="#1E1E2F", fg="white", font=("Arial", 12)).pack(side="left")
source_var = tk.StringVar()
dropdown = ttk.Combobox(source_frame, textvariable=source_var, state="readonly", font=("Arial", 12))
dropdown["values"] = list(NEWS_SOURCES.keys())
dropdown.current(0)
dropdown.pack(side="left", padx=10)


# Keyword Filter
keyword_frame = tk.Frame(root, bg="#1E1E2F")
keyword_frame.pack(pady=5)
tk.Label(keyword_frame, text="Keyword Filter:", bg="#1E1E2F", fg="white", font=("Arial", 12)).pack(side="left")
keyword_entry = tk.Entry(keyword_frame, width=30, font=("Arial", 12))
keyword_entry.pack(side="left", padx=10)


# Buttons
button_frame = tk.Frame(root, bg="#1E1E2F")
button_frame.pack(pady=10)
scrape_btn = tk.Button(button_frame, text="Scrape Headlines", command=scrape_news,
                       bg="#4CAF50", fg="white", padx=15, pady=5, font=("Arial", 12, "bold"))
scrape_btn.pack(side="left", padx=10)
save_btn = tk.Button(button_frame, text="Save to CSV", command=save_csv,
                     bg="#2196F3", fg="white", padx=15, pady=5, font=("Arial", 12, "bold"))
save_btn.pack(side="left", padx=10)
refresh_btn = tk.Button(button_frame, text="Refresh", command=refresh,
                        bg="#FF9800", fg="white", padx=15, pady=5, font=("Arial", 12, "bold"))
refresh_btn.pack(side="left", padx=10)


# Table Frame 
table_frame = tk.Frame(root)
table_frame.pack(expand=True, fill="both", padx=20, pady=10)

scrollbar = tk.Scrollbar(table_frame)
scrollbar.pack(side="right", fill="y")

columns = ("Headline", "URL")
tree = ttk.Treeview(table_frame, columns=columns, show="headings", yscrollcommand=scrollbar.set)
scrollbar.config(command=tree.yview)

style = ttk.Style()
style.theme_use("default")
style.configure("Treeview.Heading", font=("Arial", 12, "bold"),
                background="#4CAF50", foreground="white")
style.configure("Treeview", rowheight=25, font=("Arial", 11))

tree.heading("Headline", text="Headline")
tree.heading("URL", text="Article Link")
tree.column("Headline", width=600)
tree.column("URL", width=250)
tree.pack(expand=True, fill="both")
tree.bind("<Double-1>", open_article)


# Status Panel
status_frame = tk.Frame(root, bg="#2E2E3F", height=25)
status_frame.pack(side="bottom", fill="x")
status_label = tk.Label(status_frame, text="", bg="#2E2E3F", fg="white",
                        font=("Arial", 12, "italic"), anchor="center")
status_label.pack(expand=True, fill="x")

root.mainloop()