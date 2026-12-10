from argparse import ArgumentParser, Namespace


def parse_args() -> Namespace:
    parser = ArgumentParser(
        description="A powerful Python script that allows you to scrape messages and media from Telegram channels using the Telethon library. Features include real-time continuous scraping, media downloading, and data export capabilities."
    )
    parser.add_argument(
        "--add",
        "-a",
        metavar="id",
        help="Add new channel",
    )
    parser.add_argument(
        "--remove",
        "-r",
        metavar="id",
        help="Remove channel",
    )
    parser.add_argument(
        "--scrape",
        "-s",
        action="store_true",
        help="Scrape all channels",
    )
    parser.add_argument(
        "--toggle",
        "-t",
        action="store_true",
        help="Toggle media scraping",
    )
    parser.add_argument(
        "--continuous",
        "-c",
        action="store_true",
        help="Continuous scraping",
    )
    parser.add_argument(
        "--export",
        "-e",
        action="store_true",
        help="Export data",
    )
    parser.add_argument(
        "--view",
        "-v",
        action="store_true",
        help="View saved channels",
    )
    parser.add_argument(
        "--list",
        "-l",
        action="store_true",
        help="List account channels",
    )
    return parser.parse_args()
