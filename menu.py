from settings import *

class MainMenu:
    def __init__(self, fonts):
        self.fonts = fonts

        self.play_button = pygame.Rect(0,0,240,65)
        self.quit_button = pygame.Rect(0,0,240,65)

        self.play_button.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 20)
        self.quit_button.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 110)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.play_button.collidepoint(event.pos):
                return 'play'

            if self.quit_button.collidepoint(event.pos):
                    return 'quit'

    def draw_button(self, surface, rect,text):
        mouse_pos = pygame.mouse.get_pos()
        color = COLORS['gray'] if rect.collidepoint(mouse_pos) else COLORS['black']

        pygame.draw.rect(surface, color, rect, border_radius=8)
        pygame.draw.rect(surface, COLORS['white'], rect, width=3,border_radius=8)

        text_surf = self.fonts['bold'].render(text, False, 'white')
        text_rect = text_surf.get_rect(center=rect.center)

        surface.blit(text_surf, text_rect)

    def draw(self, surface):
        surface.fill(COLORS['plant'])

        title = self.fonts['dialog'].render('CREATURE BATTLE', False, COLORS['white'])
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 120))

        surface.blit(title, title_rect)

        self.draw_button(surface, self.play_button, 'PLAY')
        self.draw_button(surface, self.quit_button, 'QUIT')


