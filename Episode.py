class Episode: 
    
    def __init__(self, episode_number, german_title, english_title, episode_content):
        self.episode_number = episode_number
        self.german_title = german_title
        self.english_title = english_title
        self.episode_content = episode_content

    def __repr__(self):                      # definiert wie das objekt repraesentiert (angezeigt) wird              
        return f"{self.episode_number}: {self.german_title} / {self.english_title} - {self.episode_content}"

    # Getter  # wenn ich auf ein einzelnen Attribut zugreifen will
    def get_episode_number(self):
        return self.episode_number

    def get_german_title(self):
        return self.german_title
    
    def get_english_title(self):
        return self.english_title
    
    def get_episode_content(self):
        return self.episode_content
                                                

