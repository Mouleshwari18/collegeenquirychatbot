import tkinter as tk

# Function to send message
def send_message():
    user_input = entry.get().lower()
    chat_area.insert(tk.END, "You: " + user_input + "\n")

    if user_input == "exit":
        chat_area.insert(tk.END, "Chatbot: Thank you! Have a nice day.\n")
        root.quit()

    elif "course" in user_input:
        chat_area.insert(tk.END, "Chatbot: We offer ECE, CSE, IT, Mechanical and Civil.\n")

    elif "fee" in user_input:
        chat_area.insert(tk.END, "Chatbot: Fee ranges from 50,000 to 1,00,000 per year.\n")

    elif "location" in user_input:
        chat_area.insert(tk.END, "Chatbot: Our college is located in Tamil Nadu.\n")

    elif "placement" in user_input:
        chat_area.insert(tk.END, "Chatbot: We have 85% placement record.\n")

    elif "contact" in user_input:
        chat_area.insert(tk.END, "Chatbot: Contact us at 9876543210.\n")

    else:
        chat_area.insert(tk.END, "Chatbot: Sorry, I don't understand.\n")

    entry.delete(0, tk.END)


# Main Window
root = tk.Tk()
root.title("College Enquiry Chatbot")
root.geometry("400x500")

# Chat display area
chat_area = tk.Text(root, height=20, width=45)
chat_area.pack(pady=10)

# Entry box
entry = tk.Entry(root, width=30)
entry.pack(side=tk.LEFT, padx=10, pady=10)

# Send button
send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(side=tk.LEFT)

root.mainloop()