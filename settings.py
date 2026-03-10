from pygame import*

BLUE = (0, 0, 255)
PURPLE = (255, 0, 255)
ORANGE = (255, 128, 0)
WHITE = (255, 255, 255)

class Settings:
    def __init__(self):
        self.music_enable = True
        self.volume = 0.5
        self.host = "localhost"
        self.port = "8081"

def apply_volume(settings):
    mixer.music.set_volume(settings.volume)

def toggle_music(settings):
    settings.music_enable = not settings.music_enable
    if settings.music_enable:
        mixer.music.set_volume(settings.volume)
        mixer.music.play(-1)
    else:
        mixer.music.stop()

def increase_volume(settings):
    settings.volume = max(0, min(1, settings.volume+0.05))
    apply_volume(settings)

def decrease_volume(settings):
    settings.volume = max(0, min(1, settings.volume-0.05))
    apply_volume(settings)

class SettingsItem:
    def __init__(self, label, kind, rect, get_value, set_value, set_value_up, set_value_down):
        self.label = label
        self.kind = kind
        self.rect = rect
        self.get_value = get_value
        self.set_value = set_value
        self.set_value_up = set_value_up
        self.set_value_down = set_value_down

    def draw(self, screen, font, selected):
        bg_color = ORANGE if selected else BLUE if self.kind=="slider" else PURPLE
        draw.rect(screen, bg_color, self.rect, 
                  border_top_left_radius=20 if self.label == "Гучність" else 0,
                  border_top_right_radius=20 if self.label == "Гучність" else 0,
                  border_bottom_right_radius=20 if self.label == "Назад" else 0,
                  border_bottom_left_radius=20 if self.label == "Назад" else 0,)
        
        value = self.get_value()
        text = f"{self.label}: {value}"
        label_surface = font.render(text, True, )
        screen.blit(label_surface, label_surface.get_rect(center=self.rect.center))
def loop(screen, screen_width, screen_height, settings: Settings):
    font_object = font.SysFont("Arial", 36)
    gap = 10
    button_height = 70
    button_width = 500
    center_x = screen_width//2
    total_height = 5*button_height+4*gap
    center_y = screen_height//2

        