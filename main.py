
import os
import webbrowser
from dotenv import load_dotenv
from exa_py import Exa

# Load API key
load_dotenv()

api_key = os.getenv("EXA_API_KEY")

# Check API key
if not api_key:
    print("API key not found. Please check your .env file.")
    exit()

# Connect to Exa
exa = Exa(api_key=api_key)

# Store search history
search_history = []

print("===================================")
print("       CUSTOM SEARCH ENGINE")
print("===================================")

# Main menu
while True:

    print("\n========== MAIN MENU ==========")
    print("1. Search the Internet")
    print("2. View Search History")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    # Option 1: Search Internet
    if choice == "1":

        query = input("\nWhat do you want to search? ")

        if query.strip() == "":
            print("Please enter something to search.")
            continue

        try:
            # Search the internet
            response = exa.search(
                query,
                num_results=5
            )

            # Save search history
            search_history.append(query)

            print("\n========== SEARCH RESULTS ==========")
            print("Total results:", len(response.results))

            if len(response.results) == 0:
                print("No results found.")

            else:
                # Display results
                for index, result in enumerate(response.results, start=1):

                    print("\nResult Number:", index)
                    print("Title:", result.title)
                    print("URL:", result.url)
                    print("Relevance Score:", result.score)
                    print("-----------------------------------")

                # Open website option
                open_choice = input(
                    "\nEnter result number to open (0 to skip): "
                )

                if open_choice.isdigit():
                    open_choice = int(open_choice)

                    if 1 <= open_choice <= len(response.results):
                        webbrowser.open(
                            response.results[open_choice - 1].url
                        )
                        print("Opening website...")

                    elif open_choice != 0:
                        print("Invalid result number.")

                else:
                    print("Please enter a valid number.")

        except Exception as e:
            print("Something went wrong:", e)

    # Option 2: View Search History
    elif choice == "2":

        print("\n========== SEARCH HISTORY ==========")

        if len(search_history) == 0:
            print("No search history available.")

        else:
            for index, search in enumerate(search_history, start=1):
                print(index, ".", search)

    # Option 3: Exit
    elif choice == "3":

        print("\nThank you for using Custom Search Engine!")
        break

    # Invalid menu choice
    else:
        print("Invalid choice. Please select 1, 2, or 3.")
