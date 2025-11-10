   
from datetime import datetime

def log_task():
    """Log a new task with timestamp"""
    task = input("Enter task description: ")
    if not task.strip():
        print("Task cannot be empty!")
        return
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {task}\n"
    
    with open("log.txt", "a") as f:
        f.write(log_entry)
    
    print(f"✓ Task logged: {task}")

def view_last_tasks(n=5):
    """Display last N tasks from log file"""
    try:
        with open("log.txt", "r") as f:
            lines = f.readlines()
        
        if not lines:
            print("No tasks logged yet!")
            return
        
        # Get last N lines (or all if less than N)
        last_tasks = lines[-n:]
        
        print(f"\n{'='*50}")
        print(f"Last {len(last_tasks)} task(s):")
        print('='*50)
        
        for i, task in enumerate(reversed(last_tasks), 1):
            print(f"{i}. {task.strip()}")
        
        print('='*50)
        
    except FileNotFoundError:
        print("No tasks logged yet!")

def main():
    """Main program loop"""
    print("=" * 50)
    print("DAILY TASK LOGGER".center(50))
    print("=" * 50)
    
    while True:
        print("\n📋 Menu:")
        print("1. Log a task")
        print("2. View last 5 tasks")
        print("3. Quit")
        print("-" * 50)
        
        try:
            choice = input("Choose option (1-3): ").strip()
            
            if choice == '1':
                log_task()
            
            elif choice == '2':
                view_last_tasks(5)
            
            elif choice == '3':
                print("\n👋 Thanks for using Task Logger!")
                break
            
            else:
                print("⚠️  Invalid option! Please choose 1, 2, or 3")
        
        except KeyboardInterrupt:
            print("\n\n👋 Interrupted! Goodbye!")
            break
        except Exception as e:
            print(f"⚠️  An error occurred: {e}")

if __name__ == "__main__":
    main()
