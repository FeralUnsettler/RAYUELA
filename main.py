"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║           VENTOS DO QUADRANTE: ANTIGRAVITY                                    ║
║           Um Jardim de Garfos Forcantes - VERSÃO WEB                          ║
║                                                                               ║
║           Inspirado em Rayuela de Julio Cortázar                              ║
║           Compilado com Pygbag para WebAssembly                               ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

import pygame
import math
import random
import asyncio
from collections import deque

# ═══════════════════════════════════════════════════════════════════════════════
# CONFIGURAÇÕES
# ═══════════════════════════════════════════════════════════════════════════════

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

# Cores - Paleta Noir
VOID_BLACK = (8, 8, 12)
COMPASS_GRAY = (30, 30, 35)
CYAN_GLOW = (80, 200, 220)
CYAN_DARK = (40, 100, 110)
WHITE_SOFT = (220, 220, 225)
WHITE_DIM = (120, 120, 130)
FLASH_COLOR = (255, 255, 255)
CHAOS_RED = (180, 40, 60)

TRAIL_LENGTH = 15

# Sequência de Rayuela
RAYUELA_SEQUENCE = [73, 1, 2, 116, 3, 84, 4, 71, 5, 81, 74, 6, 7, 8, 93, 68, 9, 
                    104, 10, 65, 11, 136, 12, 106, 13, 115, 14, 114, 117, 15]

HOPELESS_WORDS = [
    "Blurred", "Lost", "Circle", "Behind", "Silence", "Void",
    "Endless", "Shadow", "Drift", "Fade", "Echo", "Hollow",
    "Between", "Nothing", "Forever", "Broken", "Falling", "Waiting"
]

POETIC_PHRASES = [
    "O labirinto se abre...",
    "Encontraste o caminho do Céu",
    "A Maga te espera do outro lado",
    "Paris dissolve-se em Buenos Aires",
    "O acaso não existe",
    "Tudo se conecta no infinito",
    "O jogo continua em outro plano",
    "Rayuela: do Céu à Terra",
    "Só se perde o que nunca se teve",
    "O absurdo é a lucidez",
    "As palavras nunca alcançam",
    "Blurred faces, lost in time",
    "The circle never ends",
    "Drifting through the void",
    "Os ventos sussurram segredos",
    "Antigravidade da alma",
]

RAINBOW_PHRASES = [
    "✧ TRANSCENDÊNCIA ALCANÇADA ✧",
    "★ O INFINITO SE REVELA ★",
    "◆ ALÉM DO LABIRINTO ◆",
]


# ═══════════════════════════════════════════════════════════════════════════════
# CLASSES DE FÍSICA
# ═══════════════════════════════════════════════════════════════════════════════

class Vector2:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Vector2(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        return Vector2(self.x - other.x, self.y - other.y)
    
    def __mul__(self, scalar):
        return Vector2(self.x * scalar, self.y * scalar)
    
    def __truediv__(self, scalar):
        if scalar != 0:
            return Vector2(self.x / scalar, self.y / scalar)
        return Vector2(0, 0)
    
    def magnitude(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)
    
    def normalize(self):
        mag = self.magnitude()
        if mag > 0:
            return self / mag
        return Vector2(0, 0)
    
    def limit(self, max_val):
        if self.magnitude() > max_val:
            return self.normalize() * max_val
        return Vector2(self.x, self.y)
    
    def copy(self):
        return Vector2(self.x, self.y)


class FloatingObject:
    def __init__(self, x, y, obj_type, content):
        self.pos = Vector2(x, y)
        self.vel = Vector2(random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5))
        self.acc = Vector2(0, 0)
        self.obj_type = obj_type
        self.content = content
        self.mass = 1.0
        self.friction = 0.995
        self.max_speed = 8.0
        self.radius = 40 if obj_type == 'number' else 25
        self.glow_phase = random.uniform(0, math.pi * 2)
        self.collision_cooldown = 0
        self.chaos_mode = False
        self.chaos_timer = 0
        self.trail = deque(maxlen=TRAIL_LENGTH)
        self.trail_color = CYAN_GLOW if obj_type == 'number' else WHITE_DIM
        self.connected = False
        self.rainbow_mode = False
        self.rainbow_timer = 0
        
    def apply_force(self, force):
        self.acc = self.acc + (force / self.mass)
    
    def apply_drift(self):
        drift = Vector2(random.uniform(-0.015, 0.015), random.uniform(-0.015, 0.015))
        self.apply_force(drift)
    
    def update(self, dt):
        self.trail.append(self.pos.copy())
        self.apply_drift()
        self.vel = self.vel + self.acc
        self.vel = self.vel * self.friction
        self.vel = self.vel.limit(self.max_speed)
        
        if self.chaos_mode:
            self.chaos_timer -= dt
            if self.chaos_timer <= 0:
                self.chaos_mode = False
        
        if self.rainbow_mode:
            self.rainbow_timer -= dt
            if self.rainbow_timer <= 0:
                self.rainbow_mode = False
        
        self.pos = self.pos + self.vel
        self.acc = Vector2(0, 0)
        self.glow_phase += 0.05
        
        if self.collision_cooldown > 0:
            self.collision_cooldown -= dt
    
    def check_bounds(self, width, height):
        margin = 10
        if self.pos.x - self.radius < margin:
            self.pos.x = margin + self.radius
            self.vel.x *= -0.8
        elif self.pos.x + self.radius > width - margin:
            self.pos.x = width - margin - self.radius
            self.vel.x *= -0.8
        if self.pos.y - self.radius < margin:
            self.pos.y = margin + self.radius
            self.vel.y *= -0.8
        elif self.pos.y + self.radius > height - margin:
            self.pos.y = height - margin - self.radius
            self.vel.y *= -0.8
    
    def trigger_chaos(self):
        self.chaos_mode = True
        self.chaos_timer = 2.0
        angle = random.uniform(0, math.pi * 2)
        force = random.uniform(15, 25)
        self.vel = Vector2(math.cos(angle) * force, math.sin(angle) * force)
    
    def draw_trail(self, screen):
        if len(self.trail) < 2:
            return
        trail_list = list(self.trail)
        for i in range(len(trail_list) - 1):
            alpha = int(255 * (i / len(trail_list)) * 0.3)
            if alpha < 5:
                continue
            color = CHAOS_RED if self.chaos_mode else self.trail_color
            thickness = max(1, int(3 * (i / len(trail_list))))
            start = (int(trail_list[i].x), int(trail_list[i].y))
            end = (int(trail_list[i + 1].x), int(trail_list[i + 1].y))
            trail_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.line(trail_surface, (*color[:3], alpha), start, end, thickness)
            screen.blit(trail_surface, (0, 0))


class NumberBubble(FloatingObject):
    def __init__(self, x, y, number):
        super().__init__(x, y, 'number', str(number))
        self.number = number
        
    def draw(self, screen, font):
        self.draw_trail(screen)
        glow_intensity = 0.5 + 0.5 * math.sin(self.glow_phase)
        
        if self.rainbow_mode:
            hue = (self.glow_phase * 50) % 360
            base_color = self._hue_to_rgb(hue)
        elif self.chaos_mode:
            base_color = CHAOS_RED
        elif self.connected:
            base_color = (100, 255, 255)
        else:
            r = int(CYAN_DARK[0] + (CYAN_GLOW[0] - CYAN_DARK[0]) * glow_intensity)
            g = int(CYAN_DARK[1] + (CYAN_GLOW[1] - CYAN_DARK[1]) * glow_intensity)
            b = int(CYAN_DARK[2] + (CYAN_GLOW[2] - CYAN_DARK[2]) * glow_intensity)
            base_color = (r, g, b)
        
        for i in range(3, 0, -1):
            alpha = int(60 / i)
            radius = self.radius + i * 4
            glow_surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surface, (*base_color[:3], alpha), (radius, radius), radius)
            screen.blit(glow_surface, (int(self.pos.x - radius), int(self.pos.y - radius)))
        
        pygame.draw.circle(screen, base_color, (int(self.pos.x), int(self.pos.y)), self.radius, 2)
        text_color = WHITE_SOFT if not self.chaos_mode else (255, 100, 100)
        text = font.render(self.content, True, text_color)
        text_rect = text.get_rect(center=(int(self.pos.x), int(self.pos.y)))
        screen.blit(text, text_rect)
    
    def _hue_to_rgb(self, hue):
        h = hue / 60
        c = 255
        x = int(c * (1 - abs(h % 2 - 1)))
        if h < 1: return (c, x, 0)
        elif h < 2: return (x, c, 0)
        elif h < 3: return (0, c, x)
        elif h < 4: return (0, x, c)
        elif h < 5: return (x, 0, c)
        else: return (c, 0, x)


class WordRect(FloatingObject):
    def __init__(self, x, y, word):
        super().__init__(x, y, 'word', word)
        self.word = word
        self.width = len(word) * 12 + 20
        self.height = 30
        self.radius = max(self.width, self.height) / 2
        self.trail_color = (100, 100, 110)
        
    def draw(self, screen, font):
        self.draw_trail(screen)
        opacity = 0.6 + 0.4 * math.sin(self.glow_phase)
        
        if self.chaos_mode:
            border_color = CHAOS_RED
            text_color = (255, 150, 150)
        else:
            gray_val = int(80 + 40 * opacity)
            border_color = (gray_val, gray_val, gray_val + 10)
            text_color = WHITE_SOFT
        
        rect = pygame.Rect(int(self.pos.x - self.width / 2), int(self.pos.y - self.height / 2),
                          self.width, self.height)
        bg_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        bg_surface.fill((20, 20, 25, int(100 * opacity)))
        screen.blit(bg_surface, rect.topleft)
        pygame.draw.rect(screen, border_color, rect, 1)
        text = font.render(self.word, True, text_color)
        text_rect = text.get_rect(center=(int(self.pos.x), int(self.pos.y)))
        screen.blit(text, text_rect)


class WindForce:
    def __init__(self):
        self.pos = Vector2(0, 0)
        self.radius = 200
        self.strength = 0.5
        self.mode = None
        self.particles = []
        
    def update(self, mouse_pos, mouse_buttons):
        self.pos = Vector2(mouse_pos[0], mouse_pos[1])
        if mouse_buttons[0]:
            self.mode = 'attract'
            self.strength = 0.8
        elif mouse_buttons[2]:
            self.mode = 'repel'
            self.strength = 1.2
        else:
            self.mode = None
        self._update_particles()
    
    def _update_particles(self):
        if self.mode:
            for _ in range(2):
                angle = random.uniform(0, math.pi * 2)
                distance = random.uniform(30, self.radius)
                x = self.pos.x + math.cos(angle) * distance
                y = self.pos.y + math.sin(angle) * distance
                self.particles.append({
                    'pos': Vector2(x, y), 'life': random.uniform(0.5, 1.0),
                    'max_life': random.uniform(0.5, 1.0), 'size': random.uniform(2, 4)
                })
        
        for p in self.particles[:]:
            p['life'] -= 0.016
            if self.mode == 'attract':
                p['pos'] = p['pos'] + (self.pos - p['pos']).normalize() * 4
            elif self.mode == 'repel':
                p['pos'] = p['pos'] + (p['pos'] - self.pos).normalize() * 5
            if p['life'] <= 0:
                self.particles.remove(p)
        
        if len(self.particles) > 100:
            self.particles = self.particles[-100:]
    
    def apply_to_object(self, obj):
        if not self.mode:
            return
        direction = obj.pos - self.pos
        distance = direction.magnitude()
        if distance < self.radius and distance > 0:
            force_magnitude = self.strength * (1 - distance / self.radius) ** 2
            force_direction = direction.normalize()
            if self.mode == 'attract':
                force = force_direction * (-force_magnitude)
            else:
                force = force_direction * (force_magnitude * 1.5)
            obj.apply_force(force)
    
    def draw(self, screen):
        if not self.mode:
            return
        color = (60, 120, 180) if self.mode == 'attract' else (180, 100, 60)
        for p in self.particles:
            alpha = int(200 * (p['life'] / p['max_life']))
            size = int(p['size'] * (p['life'] / p['max_life']))
            if size > 0:
                particle_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                pygame.draw.circle(particle_surface, (*color, alpha), (size, size), size)
                screen.blit(particle_surface, (int(p['pos'].x - size), int(p['pos'].y - size)))
        
        field_surface = pygame.Surface((self.radius * 2, self.radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(field_surface, (*color, 40), (self.radius, self.radius), self.radius, 2)
        screen.blit(field_surface, (int(self.pos.x - self.radius), int(self.pos.y - self.radius)))


class RainbowEffect:
    def __init__(self):
        self.active = False
        self.timer = 0
        self.duration = 3.0
        self.phase = 0
        self.rings = []
        
    def trigger(self):
        self.active = True
        self.timer = self.duration
        self.phase = 0
        self.rings = []
        for i in range(7):
            self.rings.append({'radius': 0, 'max_radius': 800 + i * 100, 
                              'hue': i * 51, 'delay': i * 0.1})
    
    def update(self, dt):
        if not self.active:
            return
        self.timer -= dt
        self.phase += dt
        for ring in self.rings:
            if self.phase > ring['delay']:
                ring['radius'] = min(ring['max_radius'], ring['radius'] + dt * 500)
        if self.timer <= 0:
            self.active = False
    
    def draw(self, screen):
        if not self.active:
            return
        center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        alpha_mult = min(1.0, self.timer / 1.0)
        for ring in self.rings:
            if ring['radius'] > 10:
                hue = (ring['hue'] + self.phase * 100) % 360
                color = self._hue_to_rgb(hue)
                alpha = int(100 * alpha_mult)
                ring_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                pygame.draw.circle(ring_surface, (*color, alpha), center, int(ring['radius']), 8)
                screen.blit(ring_surface, (0, 0))
    
    def _hue_to_rgb(self, hue):
        h = hue / 60
        c = 255
        x = int(c * (1 - abs(h % 2 - 1)))
        if h < 1: return (c, x, 0)
        elif h < 2: return (x, c, 0)
        elif h < 3: return (0, c, x)
        elif h < 4: return (0, x, c)
        elif h < 5: return (x, 0, c)
        else: return (c, 0, x)


class CollisionSystem:
    def __init__(self, rainbow_effect):
        self.sequence_progress = 0
        self.flash_timer = 0
        self.phrase_timer = 0
        self.current_phrase = ""
        self.chaos_triggered = False
        self.rainbow = rainbow_effect
        self.combo_count = 0
        
    def check_collisions(self, objects):
        for i, obj1 in enumerate(objects):
            for obj2 in objects[i + 1:]:
                self._resolve_collision(obj1, obj2)
    
    def _resolve_collision(self, obj1, obj2):
        direction = obj2.pos - obj1.pos
        distance = direction.magnitude()
        min_dist = obj1.radius + obj2.radius
        
        if distance < min_dist and distance > 0:
            if (obj1.obj_type == 'number' and obj2.obj_type == 'number' 
                and obj1.collision_cooldown <= 0 and obj2.collision_cooldown <= 0):
                self._check_sequence(obj1, obj2)
                obj1.collision_cooldown = 0.5
                obj2.collision_cooldown = 0.5
            
            overlap = min_dist - distance
            normal = direction.normalize()
            obj1.pos = obj1.pos - normal * (overlap / 2)
            obj2.pos = obj2.pos + normal * (overlap / 2)
            
            relative_vel = obj1.vel - obj2.vel
            vel_along_normal = relative_vel.x * normal.x + relative_vel.y * normal.y
            if vel_along_normal > 0:
                return
            
            restitution = 0.7
            impulse = -(1 + restitution) * vel_along_normal / 2
            obj1.vel = obj1.vel + normal * impulse
            obj2.vel = obj2.vel - normal * impulse
    
    def _check_sequence(self, obj1, obj2):
        if not isinstance(obj1, NumberBubble) or not isinstance(obj2, NumberBubble):
            return
        n1, n2 = obj1.number, obj2.number
        
        if self.sequence_progress < len(RAYUELA_SEQUENCE) - 1:
            current_expected = RAYUELA_SEQUENCE[self.sequence_progress]
            next_expected = RAYUELA_SEQUENCE[self.sequence_progress + 1]
            
            if {n1, n2} == {current_expected, next_expected}:
                self.sequence_progress += 1
                self.combo_count += 1
                self.flash_timer = 0.3
                obj1.connected = True
                obj2.connected = True
                self.current_phrase = random.choice(POETIC_PHRASES)
                self.phrase_timer = 3.0
                
                if self.combo_count >= 3:
                    self.combo_count = 0
                    self.rainbow.trigger()
                    self.current_phrase = random.choice(RAINBOW_PHRASES)
                    self.phrase_timer = 4.0
                    obj1.rainbow_mode = True
                    obj1.rainbow_timer = 3.0
                    obj2.rainbow_mode = True
                    obj2.rainbow_timer = 3.0
                    
            elif n1 in RAYUELA_SEQUENCE[:10] and n2 in RAYUELA_SEQUENCE[:10]:
                self.chaos_triggered = True
                self.combo_count = 0
    
    def update(self, dt, objects):
        if self.flash_timer > 0:
            self.flash_timer -= dt
        if self.phrase_timer > 0:
            self.phrase_timer -= dt
        if self.chaos_triggered:
            for obj in objects:
                obj.trigger_chaos()
            self.chaos_triggered = False
            self.sequence_progress = 0
    
    def draw_effects(self, screen, font):
        if self.flash_timer > 0:
            alpha = int(100 * (self.flash_timer / 0.3))
            flash_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            flash_surface.fill((*FLASH_COLOR, alpha))
            screen.blit(flash_surface, (0, 0))
        
        if self.phrase_timer > 0:
            alpha = min(255, int(255 * min(1, self.phrase_timer / 0.5)))
            text = font.render(self.current_phrase, True, CYAN_GLOW)
            text.set_alpha(alpha)
            rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100))
            screen.blit(text, rect)


class CompassRose:
    def __init__(self, center_x, center_y, size):
        self.center = (center_x, center_y)
        self.size = size
        
    def draw(self, screen):
        cx, cy = self.center
        for i in range(3):
            radius = self.size - i * 60
            if radius > 0:
                pygame.draw.circle(screen, COMPASS_GRAY, self.center, radius, 1)
        
        directions = [
            (0, -1, 'N'), (0, 1, 'S'), (1, 0, 'E'), (-1, 0, 'O'),
            (0.707, -0.707, 'NE'), (-0.707, -0.707, 'NO'),
            (0.707, 0.707, 'SE'), (-0.707, 0.707, 'SO')
        ]
        
        for dx, dy, label in directions:
            length = self.size if len(label) == 1 else self.size * 0.7
            end_x = cx + dx * length
            end_y = cy + dy * length
            color = COMPASS_GRAY if len(label) == 1 else (25, 25, 28)
            pygame.draw.line(screen, color, self.center, (end_x, end_y), 1)
            
            if len(label) == 1:
                font = pygame.font.Font(None, 28)
                text = font.render(label, True, (50, 50, 55))
                label_x = cx + dx * (length + 20)
                label_y = cy + dy * (length + 20)
                rect = text.get_rect(center=(label_x, label_y))
                screen.blit(text, rect)


# ═══════════════════════════════════════════════════════════════════════════════
# CLASSE PRINCIPAL - COMPATÍVEL COM PYGBAG (ASYNC)
# ═══════════════════════════════════════════════════════════════════════════════

class VentosAntigravity:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Ventos do Quadrante: Antigravity")
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        
        self.font_mono = pygame.font.Font(None, 24)
        self.font_small = pygame.font.Font(None, 18)
        self.font_title = pygame.font.Font(None, 16)
        self.font_phrase = pygame.font.Font(None, 36)
        
        self.rainbow_effect = RainbowEffect()
        self.compass = CompassRose(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, 250)
        self.wind = WindForce()
        self.collision_system = CollisionSystem(self.rainbow_effect)
        self.objects = []
        
        self._spawn_initial_objects()
        self.spawn_timer = 0
        self.spawn_interval = 3.0
        
    def _spawn_initial_objects(self):
        numbers_to_spawn = RAYUELA_SEQUENCE[:8]
        for i, num in enumerate(numbers_to_spawn):
            angle = (i / len(numbers_to_spawn)) * math.pi * 2
            distance = random.uniform(100, 200)
            x = SCREEN_WIDTH // 2 + math.cos(angle) * distance
            y = SCREEN_HEIGHT // 2 + math.sin(angle) * distance
            self.objects.append(NumberBubble(x, y, num))
        
        for word in random.sample(HOPELESS_WORDS, 6):
            x = SCREEN_WIDTH // 2 + random.uniform(-300, 300)
            y = SCREEN_HEIGHT // 2 + random.uniform(-200, 200)
            self.objects.append(WordRect(x, y, word))
    
    def _spawn_new_object(self):
        if random.random() < 0.6:
            available = [n for n in RAYUELA_SEQUENCE[:15] 
                        if not any(isinstance(o, NumberBubble) and o.number == n 
                                  for o in self.objects)]
            if available:
                num = random.choice(available)
                x = SCREEN_WIDTH // 2 + random.uniform(-50, 50)
                y = SCREEN_HEIGHT // 2 + random.uniform(-50, 50)
                self.objects.append(NumberBubble(x, y, num))
        else:
            word = random.choice(HOPELESS_WORDS)
            x = SCREEN_WIDTH // 2 + random.uniform(-50, 50)
            y = SCREEN_HEIGHT // 2 + random.uniform(-50, 50)
            self.objects.append(WordRect(x, y, word))
        
        if len(self.objects) > 20:
            for obj in self.objects:
                if isinstance(obj, WordRect):
                    self.objects.remove(obj)
                    break
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    self.objects.clear()
                    self._spawn_initial_objects()
                    self.collision_system.sequence_progress = 0
                    self.collision_system.combo_count = 0
    
    def update(self, dt):
        mouse_pos = pygame.mouse.get_pos()
        mouse_buttons = pygame.mouse.get_pressed()
        self.wind.update(mouse_pos, mouse_buttons)
        
        for obj in self.objects:
            self.wind.apply_to_object(obj)
            obj.update(dt)
            obj.check_bounds(SCREEN_WIDTH, SCREEN_HEIGHT)
        
        self.collision_system.check_collisions(self.objects)
        self.collision_system.update(dt, self.objects)
        self.rainbow_effect.update(dt)
        
        self.spawn_timer += dt
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0
            self._spawn_new_object()
    
    def draw(self):
        self.screen.fill(VOID_BLACK)
        self.compass.draw(self.screen)
        self.rainbow_effect.draw(self.screen)
        
        for obj in self.objects:
            obj.draw(self.screen, self.font_mono)
        
        self.wind.draw(self.screen)
        self.collision_system.draw_effects(self.screen, self.font_phrase)
        self._draw_hud()
        pygame.display.flip()
    
    def _draw_hud(self):
        title = self.font_title.render("VENTOS DO QUADRANTE: ANTIGRAVITY", True, (60, 60, 65))
        self.screen.blit(title, (20, 15))
        
        progress = f"Sequência: {self.collision_system.sequence_progress}/{len(RAYUELA_SEQUENCE)-1}"
        prog_text = self.font_small.render(progress, True, CYAN_GLOW)
        self.screen.blit(prog_text, (20, SCREEN_HEIGHT - 30))
        
        if self.collision_system.combo_count > 0:
            combo_text = f"Combo: {self.collision_system.combo_count}/3"
            combo_render = self.font_small.render(combo_text, True, (200, 150, 255))
            self.screen.blit(combo_render, (20, SCREEN_HEIGHT - 70))
        
        if self.collision_system.sequence_progress < len(RAYUELA_SEQUENCE) - 1:
            next_num = RAYUELA_SEQUENCE[self.collision_system.sequence_progress]
            after_num = RAYUELA_SEQUENCE[self.collision_system.sequence_progress + 1]
            hint = f"Conectar: {next_num} -> {after_num}"
        else:
            hint = "Sequência completa!"
        hint_text = self.font_small.render(hint, True, WHITE_DIM)
        self.screen.blit(hint_text, (20, SCREEN_HEIGHT - 50))
        
        inst = self.font_small.render("[Click] Atrai | [Right Click] Repele | [R] Reset", True, (50, 50, 55))
        self.screen.blit(inst, (SCREEN_WIDTH - 350, SCREEN_HEIGHT - 30))
        
        quote = self.font_title.render('"Andávamos sem nos procurar, sabendo que andávamos para nos encontrar."', 
                                       True, (35, 35, 40))
        self.screen.blit(quote, (SCREEN_WIDTH - 480, 15))


async def main():
    """Função principal assíncrona para Pygbag"""
    game = VentosAntigravity()
    
    while game.running:
        dt = game.clock.tick(FPS) / 1000.0
        game.handle_events()
        game.update(dt)
        game.draw()
        await asyncio.sleep(0)  # Necessário para Pygbag
    
    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())
