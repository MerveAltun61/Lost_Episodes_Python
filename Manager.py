from Episode import Episode
from collections import Counter

class Manager:

    def __init__(self):
        pass

    def read_episodes_from_file(self, filename):
        with open(filename, "r") as f:
            content = f.read()

        raw_episodes = content.split('****')  
        episode_list = []

        to_delete = "LOST: Inhalt der ersten Staffel (Quelle: www.lost-fans.de)"

        for episode in raw_episodes:
            episode = episode.strip()

            if not episode:
                continue

            if "www" in episode:
                episode = episode.replace(to_delete, "")

            episode_number = ""
            pos = episode.find("EPISODE")
            if pos != -1:
                episode_number = episode[pos + 8:pos + 12].strip()
                episode = episode.replace(episode[pos:pos + 12], "")

            pos_open = episode.find("(")
            pos_close = episode.find(")")
            german_title = episode[0:pos_open].strip()
            english_title = episode[pos_open + 1:pos_close].strip()

            episode = episode.replace(episode[0:pos_close + 1], "")
            episode_content = episode.strip()

            episode_object = Episode(episode_number, german_title, english_title, episode_content)
            episode_list.append(episode_object)

        return episode_list

    def sort_episode_number_and_titles(self, episode_list):
        result = []

        for episode in episode_list:
            episode_number = episode.get_episode_number()
            english_title = episode.get_english_title()
            result.append(f"{episode_number}: {english_title}")

        return result

    def display_episode_number_and_titles(self, title_list):
        for entry in title_list:
            print(entry)

    def get_episode_by_number(self, episode_list, selected_number):
        for episode in episode_list:
            if selected_number == episode.get_episode_number():
                return episode

    def get_flashbacks_for_episode(self, episode_list, selected_number):
        flashback_list = []

        for episode in episode_list:
            if selected_number == episode.get_episode_number():
                content = episode.get_episode_content()

                start_tag = "<FLASHBACK>"
                end_tag = "</FLASHBACK>"
                pos = 0

                while True:
                    start_index = content.find(start_tag, pos)
                    if start_index == -1:
                        break

                    end_index = content.find(end_tag, start_index)
                    if end_index == -1:
                        print("Warnung: fehlender </FLASHBACK>-Tag!")
                        break

                    flashback = content[start_index + len(start_tag):end_index].strip()
                    flashback_list.append(flashback)

                    pos = end_index + len(end_tag)

        return flashback_list

    def display_flashbacks(self, flashback_list):
        for i, fb in enumerate(flashback_list, 1):
            print(f"\nRückblick {i}:\n{fb}")

    def get_most_frequent_words_in_flashbacks(self, episode_list, selected_number):
        flashbacks = self.get_flashbacks_for_episode(episode_list, selected_number)

        if not flashbacks:
            print(f"Keine Rückblicke für Episode {selected_number} vorhanden.")
            return []

        full_text = " ".join(flashbacks)
        words = full_text.split()

        word_counts = Counter(words)
        most_common_words = word_counts.most_common(15)

        return most_common_words

    def display_most_frequent_words(self, word_count_list):
        if not word_count_list:
            print("Keine häufigen Wörter gefunden.")
            return

        for word, count in word_count_list:
            print(f"{count}  {word}")

    def main_menu(self):
        episode_list = []
        filename = "Lost/Lost_Staffel_1.txt"
        episode_list = self.read_episodes_from_file(filename)

        while True:
            print("\nMenü:")
            print("[1] Englische Episodentitel und Inhalt einer beliebigen Episode ausgeben")
            print("[2] Nur Rückblicke einer beliebigen Episode ausgeben")
            print("[3] Die 15 häufigsten Wörter der Rückblicke einer Episode ausgeben")
            print("[4] Hauptpersonen aller Episoden ausgeben")
            print("[9] Programm beenden")

            choice = input("Ihre Wahl: ").strip()

            if choice == '1':
                title_list = self.sort_episode_number_and_titles(episode_list)
                self.display_episode_number_and_titles(title_list)

                selected_number = input("Welchen Episodeninhalt möchtest du ausgegeben bekommen? Episodennummer: ")
                episode = self.get_episode_by_number(episode_list, selected_number)

                if episode:
                    print(episode)
                else:
                    print("Episode nicht vorhanden!")

            elif choice == "2":
                selected_number = input("Von welcher Episode sollen die Rückblicke ausgegeben werden? Eingabe: ")
                flashbacks = self.get_flashbacks_for_episode(episode_list, selected_number)
                self.display_flashbacks(flashbacks)

            elif choice == '3':
                print("**** Die 15 häufigsten Wörter ausgeben ****")
                selected_number = input("Von welcher Episode sollen die 15 häufigsten Wörter ausgegeben werden? Eingabe: ")
                word_count_list = self.get_most_frequent_words_in_flashbacks(episode_list, selected_number)
                self.display_most_frequent_words(word_count_list)

            elif choice == '4':
                print("[Funktion nicht implementiert]")

            elif choice == '9':
                print("Programm beendet.")
                break

            else:
                print("Ungültige Auswahl. Bitte erneut versuchen.")


if __name__ == "__main__":
    manager = Manager()
    manager.main_menu()