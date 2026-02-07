import os
import sys
import PyPDF2
from colorama import init, Fore, Style

# Initialize Colorama for colorful output
init(autoreset=True)

# ASCII Art Banner with Disclaimer
ASCII_ART = rf"""{Fore.BLUE}{Style.BRIGHT}
 _____  ___    ___   __________________   _   _       _            _                _______ _____ _   ___  
/  ___|/ _ \  / _ \  | ___ \  _  \  ___| | | | |     | |          | |              / / ___ \_   _| \ | \ \ 
\ `--./ /_\ \/ /_\ \ | |_/ / | | | |_    | | | |_ __ | | ___   ___| | _____ _ __  | || |_/ / | | |  \| || |
 `--. \  _  ||  _  | |  __/| | | |  _|   | | | | '_ \| |/ _ \ / __| |/ / _ \ '__| | ||  __/  | | | . ` || |
/\__/ / | | || | | | | |   | |/ /| |     | |_| | | | | | (_) | (__|   <  __/ |    | || |    _| |_| |\  || |
\____/\_| |_/\_| |_/ \_|   |___/ \_|      \___/|_| |_|_|\___/ \___|_|\_\___|_|    | |\_|    \___/\_| \_/| |
                                                                                   \_\                 /_/ 
                                                                                                           
               SAA PDF Unlocker (PIN)

{Fore.YELLOW}{Style.BRIGHT}Disclaimer: This tool must not be used for malicious activities or to cause harm.
           Use it only on files you are authorized to access.

                        © AmmarSAA
{Style.RESET_ALL}
"""

# Footer Text
FOOTER = f"""{Fore.MAGENTA}{Style.BRIGHT}
===========================================
         Thank you for using the tool!
===========================================
"""


def show_ascii_art():
    print(ASCII_ART)


def print_footer():
    print(FOOTER)


def brute_force_pdf(pdf_path, pin_length):
    total_attempts = 10**pin_length

    for pin in range(total_attempts):
        password = str(pin).zfill(pin_length)
        progress = (pin + 1) / total_attempts
        progress_percentage = progress * 100

        # Display progress on a single line
        sys.stdout.write(
            f"\r{Fore.CYAN}{Style.BRIGHT}Searching {pin_length}-digit PIN: {password} "
            f"{Fore.YELLOW}- {progress_percentage:6.2f}% done{Style.RESET_ALL}"
        )
        sys.stdout.flush()

        try:
            # Reopen the PDF for each attempt to reset its state
            with open(pdf_path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                if not reader.is_encrypted:
                    sys.stdout.write(
                        f"\r{Fore.RED}{Style.BRIGHT}The PDF is not encrypted!{' ' * 20}\n"
                    )
                    sys.stdout.flush()
                    return None

                result = reader.decrypt(password)
                if result in [1, 2]:
                    try:
                        # Verify decryption by extracting text from the first page
                        _ = reader.pages[0].extract_text()
                        sys.stdout.write(
                            f"\r{Fore.GREEN}{Style.BRIGHT}Found {pin_length}-digit PIN: {password} - 100% done{Style.RESET_ALL}\n"
                        )
                        sys.stdout.flush()
                        return password  # Stop once the correct PIN is found
                    except Exception:
                        continue
        except Exception as e:
            sys.stdout.write(
                f"\n{Fore.RED}{Style.BRIGHT}Error opening file: {e}{Style.RESET_ALL}\n"
            )
            sys.stdout.flush()
            return None

    sys.stdout.write(
        f"\r{Fore.RED}{Style.BRIGHT}{pin_length}-digit PIN not found.{' ' * 20}\n"
    )
    sys.stdout.flush()
    return None


def main():
    show_ascii_art()
    pdf_file = input(
        f"{Fore.BLUE}{Style.BRIGHT}Enter the full path to the PDF file: {Style.RESET_ALL}"
    ).strip("'\"")

    if not os.path.exists(pdf_file):
        print(f"{Fore.RED}{Style.BRIGHT}File not found: {pdf_file}{Style.RESET_ALL}")
        sys.exit(1)

    try:
        pin_length = int(
            input(
                f"{Fore.BLUE}{Style.BRIGHT}Enter the length of the PIN: {Style.RESET_ALL}"
            )
        )
    except ValueError:
        print(
            f"{Fore.RED}{Style.BRIGHT}Invalid input. Please enter a numeric value.{Style.RESET_ALL}"
        )
        sys.exit(1)

    brute_force_pdf(pdf_file, pin_length)
    print_footer()


if __name__ == "__main__":
    main()
    # Wait for user input before closing
    input(
        f"{Fore.GREEN}{Style.BRIGHT}Press Enter to close the window...{Style.RESET_ALL}"
    )
