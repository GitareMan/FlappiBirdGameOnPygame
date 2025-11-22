import pygame

class ImageButton:
    def __init__(self, x, y, width, height, image_path, hover_path, text=None, sound=None):
        self.image = pygame.image.load(image_path).convert_alpha()
        self.hover_image = pygame.image.load(hover_path).convert_alpha()
        self.rect = self.image.get_rect(topleft=(x, y))
        self.text = text
        self.sound = sound
        self.hovered = False


    def update(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos)

    def draw(self, screen):
        current_image = self.hover_image if self.hovered else self.image
        screen.blit(current_image, self.rect.topleft)

        font = pygame.font.Font(None, 36)
        text_surface = font.render(self.text, True, (255, 0, 0,))
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def is_clicked(self, event):
        return (
            event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos)
        )


class UIElement:
    def __init__(self, rect, callback=None):
        self.rect = pygame.Rect(rect)
        self.callback = callback
        self.hovered = False

    def update(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos) and self.callback:
                self.callback()

    def draw(self, surface):
        raise NotImplementedError("Override in subclass")


class UIButton(UIElement):
    def __init__(self, rect, text, font, colors, callback=None):
        super().__init__(rect, callback)
        self.text = text
        self.font = font
        self.colors = colors  # {'normal': ..., 'hover': ..., 'text': ...}

    def draw(self, surface):
        color = self.colors['hover'] if self.hovered else self.colors['normal']
        pygame.draw.rect(surface, color, self.rect, border_radius=8)

        text_surf = self.font.render(self.text, True, self.colors['text'])
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos) and self.callback:
                self.callback()  # ← вот здесь вызывается start_game()


class UIManager:
    def __init__(self):
        self.elements = []

    def add(self, element):
        self.elements.append(element)

    def update(self, mouse_pos):
        for el in self.elements:
            el.update(mouse_pos)

    def handle_event(self, event):
        for el in self.elements:
            el.handle_event(event)

    def draw(self, surface):
        for el in self.elements:
            el.draw(surface)
