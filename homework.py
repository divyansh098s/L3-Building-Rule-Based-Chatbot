import re, random
import time
from colorama import Fore, Style, init

# Initialize colorama (autoreset ensures each print resets after use)
init(autoreset=True)

# --- NLP PREPARATION DOCUMENTATION ---
# Note for future integration:
# The current chatbot relies heavily on keywords and specific regex patterns (e.g.,
# 'weather in [city]'). NLP would allow for:
# 1. Intent Recognition: Understanding the user's goal (e.g., 'GetWeather') even if they
#    say, "Will I need a coat in London?" (Current system would miss this).
# 2. Entity Extraction: Reliably pulling out entities like city names and dates
#    without explicit regex group matching.
# 3. Context Management: Remembering the last city mentioned, allowing follow-up
#    questions like "And what about the time there?" without repeating the city.
# ------------------------------------

# --- CHATBOT DATA ---
# Destination, Joke, and new feature data
destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}
jokes = [
    "Why don't programmers like nature? Too many bugs!",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do travelers always feel warm? Because of all their hot spots!"
]
weather_simulations = {
    "london": "A cool 12°C with light rain. Pack an umbrella!",
    "tokyo": "Sunny and mild, 21°C. Perfect for walking.",
    "new york": "Cloudy, 15°C. Bring a jacket.",
    "paris": "Gorgeous 18°C, chance of afternoon showers."
}
news_headlines = [
    "Global travel restrictions ease in three new countries.",
    "New high-speed train route opens in Europe.",
    "Study finds travelers prioritize sustainability."
]

# --- HELPER FUNCTIONS ---

# Helper function to normalize user input (remove extra spaces, make lowercase)
def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

# --- FEATURE FUNCTIONS (New Functionalities) ---

# Simulate weather lookup based on city extraction via regex
def simulate_weather(city=None):
    if city:
        city = city.strip().lower()
        if city in weather_simulations:
            response = weather_simulations[city]
            print(Fore.CYAN + "TravelBot: " + Fore.GREEN + Style.BRIGHT + f"The forecast for {city.title()}: {response}" + Style.RESET_ALL)
            return city # Return the city for simple memory tracking
        else:
            print(Fore.CYAN + f"TravelBot: Sorry, I only have simulated weather for {', '.join(w.title() for w in weather_simulations.keys())}.")
    else:
        print(Fore.RED + "TravelBot: I need a city name. Try: 'What is the weather in Paris?'")
    return None

# Provide a random news update
def get_news_updates():
    headline = random.choice(news_headlines)
    print(Fore.CYAN + "TravelBot: " + Fore.BLUE + Style.BRIGHT + f"Travel News Update: {headline}" + Style.RESET_ALL)

# Simulate local time for a city via regex extraction
def get_local_time(city=None):
    # This simulation provides a fictional time offset relative to the current local time
    if city:
        city = city.strip().lower()
        if city == "tokyo":
            offset = 9
        elif city == "london":
            offset = 1
        elif city == "new york":
            offset = -4
        elif city == "paris":
            offset = 2
        else:
            print(Fore.RED + f"TravelBot: I don't have the time for {city.title()}.")
            return None

        current_utc_hour = time.gmtime().tm_hour
        local_hour = (current_utc_hour + offset) % 24
        
        # Simple formatting of the time
        time_str = f"{local_hour:02d}:{time.gmtime().tm_min:02d}"
        
        print(Fore.CYAN + "TravelBot: " + Fore.GREEN + Style.BRIGHT + f"The current simulated local time in {city.title()} is {time_str}." + Style.RESET_ALL)
        return city
    else:
        print(Fore.RED + "TravelBot: Please tell me which city you want the time for. E.g., 'time in Tokyo'.")
    return None

# --- EXISTING/CORE FUNCTIONS ---

# Provide travel recommendations (recursive if user rejects suggestions)
def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")
    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)
    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBot: How about {suggestion}?")
        print(Fore.CYAN + "TravelBot: Do you like it? (yes/no)")
        answer = input(Fore.YELLOW + "You: ").lower()
        
        if answer == "yes":
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy {suggestion}!")
        elif answer == "no":
            print(Fore.RED + "TravelBot: Let's try another.")
            recommend()
        else:
            print(Fore.RED + "TravelBot: I'll suggest again.")
            recommend()
    else:
        print(Fore.RED + "TravelBot: Sorry, I don't have that type of destination.")
    show_help()

# Offer packing tips based on user’s destination and duration
def packing_tips():
    print(Fore.CYAN + "TravelBot: Where to?")
    location = normalize_input(input(Fore.YELLOW + "You: "))
    print(Fore.CYAN + "TravelBot: How many days?")
    days = input(Fore.YELLOW + "You: ")
    
    # Enhanced visual style for tips
    print(Fore.CYAN + "\nTravelBot: " + Fore.GREEN + Style.BRIGHT + f"Packing tips for {days} days in {location.title()}:" + Style.RESET_ALL)
    print(Fore.GREEN + "- Pack versatile clothes (layering is key).")
    print(Fore.GREEN + "- Bring chargers, universal adapters, and a power bank.")
    print(Fore.GREEN + "- Always check the weather forecast right before departure.")

# Tell a random joke
def tell_joke():
    # Joke text is bright yellow
    print(Fore.CYAN + "TravelBot: " + Fore.YELLOW + Style.BRIGHT + random.choice(jokes) + Style.RESET_ALL)

# Display help menu (Updated for new features)
def show_help():
    print(Fore.MAGENTA + "\n--- TravelBot Help ---")
    print(Fore.GREEN + "- Suggest travel spots (say 'recommendation' or 'suggest')")
    print(Fore.GREEN + "- Offer packing tips (say 'packing' or 'pack')")
    print(Fore.GREEN + "- Check weather (say 'weather in [City]')")
    print(Fore.GREEN + "- Get local time (say 'time in [City]')")
    print(Fore.GREEN + "- Get travel news (say 'news' or 'updates')")
    print(Fore.GREEN + "- Tell a joke (say 'joke' or 'funny')")
    print(Fore.CYAN + "Type 'exit' or 'bye' to end.\n")

# --- MAIN CHAT LOOP ---
def chat():
    print(Fore.CYAN + "Hello! I'm TravelBot, your helpful travel planning assistant.")
    
    # Simple memory initialized
    name = "Traveler"
    last_city = None
    
    # Get user name
    user_name_input = input(Fore.YELLOW + "What's your name? ")
    if user_name_input.strip():
        name = user_name_input.strip()
    
    print(Fore.GREEN + f"Nice to meet you, {name}! I can help you plan your next trip.")
    
    show_help()
    
    while True:
        user_input = input(Fore.YELLOW + f"{name}: ")
        user_input = normalize_input(user_input)
        
        # --- KEYWORD AND REGEX MATCHING (Improved Input Handling) ---
        
        handled = False

        # 1. Recommendation/Suggestion
        if re.search(r'recommend|suggest|where to go|trip idea', user_input):
            recommend()
            handled = True
            
        # 2. Packing Tips
        elif re.search(r'pack|packing|luggage|what to bring', user_input):
            packing_tips()
            handled = True
            
        # 3. Weather Simulation (Regex extraction)
        elif re.search(r'(weather|forecast|temp|temperature)', user_input):
            match = re.search(r'(?:weather|forecast|temp|temperature)\s+in\s+([a-zA-Z\s]+)', user_input)
            if match:
                city = match.group(1).strip()
                result = simulate_weather(city)
                if result:
                    last_city = result # Update simple memory
                handled = True
            elif last_city:
                # Simple contextual follow-up using memory
                print(Fore.CYAN + f"TravelBot: Checking the weather for the last city you asked about, {last_city.title()}...")
                simulate_weather(last_city)
                handled = True
            else:
                 # If only "weather" is typed but no city
                print(Fore.RED + "TravelBot: Please specify a city for the weather, or check the help menu.")
                handled = True
                
        # 4. Local Time (Regex extraction)
        elif re.search(r'(time|o\'clock|local time)', user_input):
            match = re.search(r'(?:time|o\'clock)\s+in\s+([a-zA-Z\s]+)', user_input)
            if match:
                city = match.group(1).strip()
                result = get_local_time(city)
                if result:
                    last_city = result # Update simple memory
                handled = True
            elif last_city:
                # Simple contextual follow-up using memory
                print(Fore.CYAN + f"TravelBot: Checking the time for the last city you asked about, {last_city.title()}...")
                get_local_time(last_city)
                handled = True
            else:
                print(Fore.RED + "TravelBot: Please specify a city for the time.")
                handled = True
                
        # 5. News Updates
        elif re.search(r'news|updates|headlines|what happened', user_input):
            get_news_updates()
            handled = True
            
        # 6. Joke
        elif re.search(r'joke|funny|laugh|tell me something', user_input):
            tell_joke()
            handled = True
            
        # 7. Help/Instructions
        elif re.search(r'help|instructions|what can you do', user_input):
            show_help()
            handled = True
            
        # 8. Exit/Quit
        elif re.search(r'exit|bye|quit|goodbye', user_input):
            print(Fore.CYAN + f"TravelBot: Safe travels, {name}! Goodbye!")
            break
            
        # 9. Fallback (Unhandle Input)
        if not handled:
            print(Fore.RED + "TravelBot: I'm a simple bot and couldn't understand that. Could you rephrase or type 'help'?")

# Run the chatbot
if __name__ == "__main__":
    chat()