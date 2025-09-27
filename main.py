# CLI version of the stock screener agent
from colorama import Fore 
from graph_utils import run_query

if __name__ == '__main__': 
    print("🚀 AI Stock Screener - CLI Version")
    print("Type 'quit' to exit\n")
    
    while True: 
        prompt = input("🤖 Pass your prompt here: ")
        
        if prompt.lower() in ['quit', 'exit', 'q']:
            print("👋 Goodbye!")
            break
            
        try:
            result = run_query(prompt, "cli_session")
            print(Fore.LIGHTYELLOW_EX + result + Fore.RESET)
            print("\n" + "="*50 + "\n")
        except Exception as e:
            print(Fore.RED + f"Error: {str(e)}" + Fore.RESET)