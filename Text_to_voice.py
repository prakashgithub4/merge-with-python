import win32com.client


def main():
    speaker = win32com.client.Dispatch("SAPI.SpVoice")
    names = ["Rahul", "Amit", "Priya", "Suman", "Prakash"]

    # Combine intro and list of names into a single natural sentence
    formatted_names = ", ".join(names)
    shoutout_message = f"Congratulations guys! Today's shoutout goes to {formatted_names}."
    outro_message = "Today's session is over. Goodbye!"

    # Speak messages smoothly without repetitive calls in a loop
    speaker.Speak(shoutout_message)
    speaker.Speak(outro_message)


if __name__ == "__main__":
    main()
