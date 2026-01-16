"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║           VENTOS DO QUADRANTE: ANTIGRAVITY                                    ║
║           Um Jardim de Garfos Forcantes                                       ║
║                                                                               ║
║           Inspirado em Rayuela de Julio Cortázar                              ║
║           "Andávamos sem nos procurar, mas sabendo que andávamos para         ║
║            nos encontrar."                                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝

    VERSÃO 2.0 - COM TRAILS, SONS AMBIENTE E EFEITOS ARCO-ÍRIS
"""

import pygame
import math
import random
import array
from dataclasses import dataclass, field
from typing import List, Tuple, Optional, Deque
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

# Configuração de trails
TRAIL_LENGTH = 15
TRAIL_FADE = True

# Sequência de Rayuela (capítulos na ordem de leitura alternativa)
RAYUELA_SEQUENCE = [73, 1, 2, 116, 3, 84, 4, 71, 5, 81, 74, 6, 7, 8, 93, 68, 9, 
                    104, 10, 65, 11, 136, 12, 106, 13, 115, 14, 114, 117, 15, 
                    120, 16, 137, 17, 97, 18, 153, 19, 90, 20, 126, 21, 79, 22]

# Fragmentos de "Hopeless" e outras palavras poéticas
HOPELESS_WORDS = [
    "Blurred", "Lost", "Circle", "Behind", "Silence", "Void",
    "Endless", "Shadow", "Drift", "Fade", "Echo", "Hollow",
    "Between", "Nothing", "Forever", "Broken", "Falling", "Waiting",
    "Hopeless", "Nowhere", "Distance", "Memory", "Forgotten", "Gone"
]

# Frases poéticas expandidas - Cortázar, Rayuela e mais
POETIC_PHRASES = [
    # Rayuela
    "O labirinto se abre...",
    "Encontraste o caminho do Céu",
    "A Maga te espera do outro lado",
    "Paris dissolve-se em Buenos Aires",
    "O acaso não existe",
    "Tudo se conecta no infinito",
    "O jogo continua em outro plano",
    "Rayuela: do Céu à Terra",
    "Oliveira caminha pelas ruas",
    "O Club da Serpente te observa",
    
    # Mais frases de Cortázar
    "Só se perde o que realmente nunca se teve",
    "O absurdo é a lucidez",
    "Entre dormir e velar existe um terceiro território",
    "As palavras nunca alcançam",
    "Toco teu livro, tua forma de atardecer",
    "No fundo sabíamos que não podíamos ir a lugar nenhum",
    "A vida é uma antologia de histórias",
    "Cada um tem seu fantasma particular",
    
    # Ventos do Quadrante / Hopeless
    "Blurred faces, lost in time",
    "The circle never ends",
    "Behind the silence, echoes remain",
    "Drifting through the void",
    "Hopeless but beautiful",
    "Nowhere is everywhere",
    
    # Poéticas originais
    "Os ventos sussurram segredos",
    "Antigravidade da alma",
    "O centro é em todo lugar",
    "Flutuar é existir",
    "O caos é apenas ordem incompreendida",
    "Entre os números, poesia",
]

# Frases especiais para grandes sequências (arco-íris)
RAINBOW_PHRASES = [
    "✧ TRANSCENDÊNCIA ALCANÇADA ✧",
    "★ O INFINITO SE REVELA ★",
    "◆ ALÉM DO LABIRINTO ◆",
    "❋ A LUZ DE TODOS OS VENTOS ❋",
    "✦ RAYUELA COMPLETA ✦",
]


# ═══════════════════════════════════════════════════════════════════════════════
# SISTEMA DE ÁUDIO - SONS AMBIENTE DE VENTO
# ═══════════════════════════════════════════════════════════════════════════════

class AmbientSoundSystem:
    """Sistema de som ambiente procedural - ventos e atmosfera"""
    
    def __init__(self):
        self.enabled = True
        self.sample_rate = 22050
        self.channels = 1
        self.buffer_size = 512
        
        try:
            pygame.mixer.init(frequency=self.sample_rate, size=-16, 
                            channels=self.channels, buffer=self.buffer_size)
            self._generate_sounds()
            self.initialized = True
        except Exception as e:
            print(f"Aviso: Sistema de som não pôde ser inicializado: {e}")
            self.initialized = False
    
    def _generate_sounds(self):
        """Gera sons procedurais"""
        # Som de vento (white noise filtrado)
        self.wind_sound = self._generate_wind_noise(3.0)  # 3 segundos
        
        # Som de conexão (tom suave)
        self.connect_sound = self._generate_connection_tone(0.3)
        
        # Som de caos (noise burst)
        self.chaos_sound = self._generate_chaos_burst(0.5)
        
        # Som de arco-íris (acorde ascendente)
        self.rainbow_sound = self._generate_rainbow_chord(1.5)
    
    def _generate_wind_noise(self, duration: float) -> pygame.mixer.Sound:
        """Gera som de vento (ruído rosa filtrado)"""
        num_samples = int(self.sample_rate * duration)
        samples = array.array('h')
        
        # Pink noise approximation
        b0 = b1 = b2 = b3 = b4 = b5 = b6 = 0
        
        for i in range(num_samples):
            white = random.uniform(-1, 1)
            b0 = 0.99886 * b0 + white * 0.0555179
            b1 = 0.99332 * b1 + white * 0.0750759
            b2 = 0.96900 * b2 + white * 0.1538520
            b3 = 0.86650 * b3 + white * 0.3104856
            b4 = 0.55000 * b4 + white * 0.5329522
            b5 = -0.7616 * b5 - white * 0.0168980
            
            pink = b0 + b1 + b2 + b3 + b4 + b5 + b6 + white * 0.5362
            b6 = white * 0.115926
            
            # Modulação lenta para simular rajadas
            modulation = 0.5 + 0.5 * math.sin(i / self.sample_rate * 0.3 * math.pi)
            
            sample = int(pink * 1500 * modulation)  # Volume baixo
            sample = max(-32767, min(32767, sample))
            samples.append(sample)
        
        sound = pygame.mixer.Sound(buffer=samples)
        sound.set_volume(0.15)
        return sound
    
    def _generate_connection_tone(self, duration: float) -> pygame.mixer.Sound:
        """Gera tom suave de conexão"""
        num_samples = int(self.sample_rate * duration)
        samples = array.array('h')
        
        freq = 440  # Lá
        
        for i in range(num_samples):
            t = i / self.sample_rate
            # Envelope ADSR simples
            envelope = math.sin(t / duration * math.pi)  # Fade in/out
            
            # Tom com harmônicos suaves
            wave = (math.sin(2 * math.pi * freq * t) * 0.6 +
                   math.sin(2 * math.pi * freq * 2 * t) * 0.3 +
                   math.sin(2 * math.pi * freq * 3 * t) * 0.1)
            
            sample = int(wave * envelope * 8000)
            sample = max(-32767, min(32767, sample))
            samples.append(sample)
        
        sound = pygame.mixer.Sound(buffer=samples)
        sound.set_volume(0.3)
        return sound
    
    def _generate_chaos_burst(self, duration: float) -> pygame.mixer.Sound:
        """Gera burst de ruído para caos"""
        num_samples = int(self.sample_rate * duration)
        samples = array.array('h')
        
        for i in range(num_samples):
            t = i / self.sample_rate
            envelope = math.exp(-t * 5)  # Decay exponencial
            
            noise = random.uniform(-1, 1)
            # Adiciona frequências graves
            low = math.sin(2 * math.pi * 80 * t + noise * 2)
            
            sample = int((noise * 0.7 + low * 0.3) * envelope * 12000)
            sample = max(-32767, min(32767, sample))
            samples.append(sample)
        
        sound = pygame.mixer.Sound(buffer=samples)
        sound.set_volume(0.4)
        return sound
    
    def _generate_rainbow_chord(self, duration: float) -> pygame.mixer.Sound:
        """Gera acorde ascendente para efeito arco-íris"""
        num_samples = int(self.sample_rate * duration)
        samples = array.array('h')
        
        # Acorde maior ascendente
        base_freq = 261.63  # Dó
        ratios = [1, 1.25, 1.5, 2]  # Dó, Mi, Sol, Dó (oitava)
        
        for i in range(num_samples):
            t = i / self.sample_rate
            progress = t / duration
            
            # Envelope com fade in/out suave
            envelope = math.sin(progress * math.pi) ** 0.5
            
            wave = 0
            for j, ratio in enumerate(ratios):
                freq = base_freq * ratio * (1 + progress * 0.5)  # Pitch rise
                delay = j * 0.1  # Arpegio
                if t > delay:
                    local_t = t - delay
                    wave += math.sin(2 * math.pi * freq * local_t) * (0.4 - j * 0.05)
            
            sample = int(wave * envelope * 10000)
            sample = max(-32767, min(32767, sample))
            samples.append(sample)
        
        sound = pygame.mixer.Sound(buffer=samples)
        sound.set_volume(0.5)
        return sound
    
    def start_ambient(self):
        """Inicia loop de som ambiente"""
        if self.initialized and self.enabled:
            self.wind_sound.play(loops=-1)
    
    def stop_ambient(self):
        """Para som ambiente"""
        if self.initialized:
            self.wind_sound.stop()
    
    def play_connect(self):
        """Toca som de conexão"""
        if self.initialized and self.enabled:
            self.connect_sound.play()
    
    def play_chaos(self):
        """Toca som de caos"""
        if self.initialized and self.enabled:
            self.chaos_sound.play()
    
    def play_rainbow(self):
        """Toca som de arco-íris"""
        if self.initialized and self.enabled:
            self.rainbow_sound.play()
    
    def toggle(self):
        """Liga/desliga som"""
        self.enabled = not self.enabled
        if not self.enabled:
            self.stop_ambient()
        else:
            self.start_ambient()


# ═══════════════════════════════════════════════════════════════════════════════
# CLASSES DE FÍSICA VETORIAL
# ═══════════════════════════════════════════════════════════════════════════════

@dataclass
class Vector2:
    """Vetor 2D para física"""
    x: float
    y: float
    
    def __add__(self, other: 'Vector2') -> 'Vector2':
        return Vector2(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other: 'Vector2') -> 'Vector2':
        return Vector2(self.x - other.x, self.y - other.y)
    
    def __mul__(self, scalar: float) -> 'Vector2':
        return Vector2(self.x * scalar, self.y * scalar)
    
    def __truediv__(self, scalar: float) -> 'Vector2':
        if scalar != 0:
            return Vector2(self.x / scalar, self.y / scalar)
        return Vector2(0, 0)
    
    def magnitude(self) -> float:
        return math.sqrt(self.x ** 2 + self.y ** 2)
    
    def normalize(self) -> 'Vector2':
        mag = self.magnitude()
        if mag > 0:
            return self / mag
        return Vector2(0, 0)
    
    def limit(self, max_val: float) -> 'Vector2':
        if self.magnitude() > max_val:
            return self.normalize() * max_val
        return Vector2(self.x, self.y)
    
    def tuple(self) -> Tuple[float, float]:
        return (self.x, self.y)
    
    def copy(self) -> 'Vector2':
        return Vector2(self.x, self.y)


class FloatingObject:
    """Objeto flutuante base com física e trails"""
    
    def __init__(self, x: float, y: float, obj_type: str, content: str):
        self.pos = Vector2(x, y)
        self.vel = Vector2(random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5))
        self.acc = Vector2(0, 0)
        self.obj_type = obj_type  # 'number' ou 'word'
        self.content = content
        self.mass = 1.0
        self.friction = 0.995
        self.max_speed = 8.0
        self.radius = 35 if obj_type == 'number' else 25
        self.width = 0
        self.height = 0
        self.alpha = 255
        self.glow_phase = random.uniform(0, math.pi * 2)
        self.is_active = True
        self.collision_cooldown = 0
        self.chaos_mode = False
        self.chaos_timer = 0
        
        # Sistema de trails
        self.trail: Deque[Vector2] = deque(maxlen=TRAIL_LENGTH)
        self.trail_color = CYAN_GLOW if obj_type == 'number' else WHITE_DIM
        
    def apply_force(self, force: Vector2):
        """Aplica força considerando a massa"""
        self.acc = self.acc + (force / self.mass)
    
    def apply_drift(self):
        """Aplica deriva aleatória sutil"""
        drift = Vector2(
            random.uniform(-0.02, 0.02),
            random.uniform(-0.02, 0.02)
        )
        self.apply_force(drift)
    
    def update(self, dt: float):
        """Atualiza física do objeto"""
        # Salva posição para trail
        self.trail.append(self.pos.copy())
        
        # Aplica deriva
        self.apply_drift()
        
        # Integração de velocidade
        self.vel = self.vel + self.acc
        self.vel = self.vel * self.friction
        self.vel = self.vel.limit(self.max_speed)
        
        # Modo caos
        if self.chaos_mode:
            self.chaos_timer -= dt
            if self.chaos_timer <= 0:
                self.chaos_mode = False
        
        # Integração de posição
        self.pos = self.pos + self.vel
        
        # Reset aceleração
        self.acc = Vector2(0, 0)
        
        # Atualiza fase de brilho
        self.glow_phase += 0.05
        
        # Cooldown de colisão
        if self.collision_cooldown > 0:
            self.collision_cooldown -= dt
    
    def check_bounds(self, width: int, height: int):
        """Rebate nas bordas da tela"""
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
        """Ativa modo caos"""
        self.chaos_mode = True
        self.chaos_timer = 2.0
        angle = random.uniform(0, math.pi * 2)
        force = random.uniform(15, 25)
        self.vel = Vector2(math.cos(angle) * force, math.sin(angle) * force)
    
    def draw_trail(self, screen: pygame.Surface):
        """Desenha o rastro do objeto"""
        if len(self.trail) < 2:
            return
        
        trail_list = list(self.trail)
        for i in range(len(trail_list) - 1):
            # Fade baseado na posição no trail
            alpha = int(255 * (i / len(trail_list)) * 0.3)
            if alpha < 5:
                continue
            
            # Cor do trail
            if self.chaos_mode:
                color = (*CHAOS_RED[:3], alpha)
            else:
                color = (*self.trail_color[:3], alpha)
            
            # Espessura diminui
            thickness = max(1, int(3 * (i / len(trail_list))))
            
            # Desenha segmento
            start = (int(trail_list[i].x), int(trail_list[i].y))
            end = (int(trail_list[i + 1].x), int(trail_list[i + 1].y))
            
            # Surface com alpha
            trail_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.line(trail_surface, color, start, end, thickness)
            screen.blit(trail_surface, (0, 0))


class NumberBubble(FloatingObject):
    """Bolha com número de Rayuela"""
    
    def __init__(self, x: float, y: float, number: int):
        super().__init__(x, y, 'number', str(number))
        self.number = number
        self.radius = 40
        self.connected = False
        self.pulse = 0
        self.rainbow_mode = False
        self.rainbow_timer = 0
        
    def draw(self, screen: pygame.Surface, font: pygame.font.Font):
        """Desenha a bolha ciana"""
        # Desenha trail primeiro
        self.draw_trail(screen)
        
        # Calcula brilho pulsante
        glow_intensity = 0.5 + 0.5 * math.sin(self.glow_phase)
        
        # Cor base com variação
        if self.rainbow_mode:
            # Cor arco-íris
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
        
        # Desenha círculos concêntricos (efeito de brilho)
        for i in range(3, 0, -1):
            alpha = int(60 / i)
            radius = self.radius + i * 4
            glow_surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
            glow_color = (*base_color[:3], alpha)
            pygame.draw.circle(glow_surface, glow_color, (radius, radius), radius)
            screen.blit(glow_surface, 
                       (int(self.pos.x - radius), int(self.pos.y - radius)))
        
        # Círculo principal
        pygame.draw.circle(screen, base_color, 
                          (int(self.pos.x), int(self.pos.y)), self.radius, 2)
        
        # Número
        text_color = WHITE_SOFT if not self.chaos_mode else (255, 100, 100)
        text = font.render(self.content, True, text_color)
        text_rect = text.get_rect(center=(int(self.pos.x), int(self.pos.y)))
        screen.blit(text, text_rect)
    
    def _hue_to_rgb(self, hue: float) -> Tuple[int, int, int]:
        """Converte hue (0-360) para RGB"""
        h = hue / 60
        c = 255
        x = int(c * (1 - abs(h % 2 - 1)))
        
        if h < 1:
            return (c, x, 0)
        elif h < 2:
            return (x, c, 0)
        elif h < 3:
            return (0, c, x)
        elif h < 4:
            return (0, x, c)
        elif h < 5:
            return (x, 0, c)
        else:
            return (c, 0, x)
    
    def update(self, dt: float):
        super().update(dt)
        if self.rainbow_mode:
            self.rainbow_timer -= dt
            if self.rainbow_timer <= 0:
                self.rainbow_mode = False


class WordRect(FloatingObject):
    """Retângulo com palavra"""
    
    def __init__(self, x: float, y: float, word: str):
        super().__init__(x, y, 'word', word)
        self.word = word
        self.width = len(word) * 12 + 20
        self.height = 30
        self.radius = max(self.width, self.height) / 2
        self.trail_color = (100, 100, 110)
        
    def draw(self, screen: pygame.Surface, font: pygame.font.Font):
        """Desenha o retângulo com palavra"""
        # Desenha trail
        self.draw_trail(screen)
        
        # Calcula opacidade pulsante
        opacity = 0.6 + 0.4 * math.sin(self.glow_phase)
        
        if self.chaos_mode:
            border_color = CHAOS_RED
            text_color = (255, 150, 150)
        else:
            gray_val = int(80 + 40 * opacity)
            border_color = (gray_val, gray_val, gray_val + 10)
            text_color = WHITE_SOFT
        
        # Retângulo
        rect = pygame.Rect(
            int(self.pos.x - self.width / 2),
            int(self.pos.y - self.height / 2),
            self.width,
            self.height
        )
        
        # Fundo semi-transparente
        bg_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        bg_surface.fill((20, 20, 25, int(100 * opacity)))
        screen.blit(bg_surface, rect.topleft)
        
        # Borda
        pygame.draw.rect(screen, border_color, rect, 1)
        
        # Texto
        text = font.render(self.word, True, text_color)
        text_rect = text.get_rect(center=(int(self.pos.x), int(self.pos.y)))
        screen.blit(text, text_rect)


# ═══════════════════════════════════════════════════════════════════════════════
# SISTEMA DE VENTO (FORÇA DO MOUSE)
# ═══════════════════════════════════════════════════════════════════════════════

class WindForce:
    """Campo de força controlado pelo mouse"""
    
    def __init__(self):
        self.pos = Vector2(0, 0)
        self.radius = 200
        self.strength = 0.5
        self.mode = None  # 'attract', 'repel', ou None
        self.particles = []
        
    def update(self, mouse_pos: Tuple[int, int], mouse_buttons: Tuple[bool, bool, bool]):
        """Atualiza posição e modo do vento"""
        self.pos = Vector2(mouse_pos[0], mouse_pos[1])
        
        if mouse_buttons[0]:  # Botão esquerdo - Gravidade
            self.mode = 'attract'
            self.strength = 0.8
        elif mouse_buttons[2]:  # Botão direito - Antigravidade
            self.mode = 'repel'
            self.strength = 1.2
        else:
            self.mode = None
            
        # Atualiza partículas visuais
        self._update_particles()
    
    def _update_particles(self):
        """Cria partículas visuais do vento"""
        if self.mode:
            for _ in range(3):  # Mais partículas
                angle = random.uniform(0, math.pi * 2)
                distance = random.uniform(30, self.radius)
                x = self.pos.x + math.cos(angle) * distance
                y = self.pos.y + math.sin(angle) * distance
                life = random.uniform(0.5, 1.0)
                self.particles.append({
                    'pos': Vector2(x, y),
                    'life': life,
                    'max_life': life,
                    'angle': angle,
                    'size': random.uniform(2, 5)
                })
        
        # Atualiza partículas existentes
        for p in self.particles[:]:
            p['life'] -= 0.016
            if self.mode == 'attract':
                p['pos'] = p['pos'] + (self.pos - p['pos']).normalize() * 4
            elif self.mode == 'repel':
                p['pos'] = p['pos'] + (p['pos'] - self.pos).normalize() * 5
            
            if p['life'] <= 0:
                self.particles.remove(p)
        
        # Limita número de partículas
        if len(self.particles) > 150:
            self.particles = self.particles[-150:]
    
    def apply_to_object(self, obj: FloatingObject):
        """Aplica força do vento a um objeto"""
        if not self.mode:
            return
            
        direction = obj.pos - self.pos
        distance = direction.magnitude()
        
        if distance < self.radius and distance > 0:
            # Força inversamente proporcional à distância
            force_magnitude = self.strength * (1 - distance / self.radius) ** 2
            force_direction = direction.normalize()
            
            if self.mode == 'attract':
                force = force_direction * (-force_magnitude)
            else:  # repel
                force = force_direction * (force_magnitude * 1.5)
            
            obj.apply_force(force)
    
    def draw(self, screen: pygame.Surface):
        """Desenha visualização do campo de força"""
        if not self.mode:
            return
            
        # Cor baseada no modo
        if self.mode == 'attract':
            color = (60, 120, 180)
        else:
            color = (180, 100, 60)
        
        # Desenha partículas
        for p in self.particles:
            alpha = int(200 * (p['life'] / p['max_life']))
            size = int(p['size'] * (p['life'] / p['max_life']))
            if size > 0:
                particle_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                pygame.draw.circle(particle_surface, (*color, alpha), (size, size), size)
                screen.blit(particle_surface, 
                           (int(p['pos'].x - size), int(p['pos'].y - size)))
        
        # Círculo do campo
        field_surface = pygame.Surface((self.radius * 2, self.radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(field_surface, (*color, 40), 
                          (self.radius, self.radius), self.radius, 2)
        # Círculo interno
        pygame.draw.circle(field_surface, (*color, 20), 
                          (self.radius, self.radius), self.radius // 2, 1)
        screen.blit(field_surface, 
                   (int(self.pos.x - self.radius), int(self.pos.y - self.radius)))


# ═══════════════════════════════════════════════════════════════════════════════
# EFEITO ARCO-ÍRIS
# ═══════════════════════════════════════════════════════════════════════════════

class RainbowEffect:
    """Efeito visual de arco-íris na tela"""
    
    def __init__(self):
        self.active = False
        self.timer = 0
        self.duration = 3.0
        self.phase = 0
        self.rings = []
        
    def trigger(self):
        """Ativa o efeito arco-íris"""
        self.active = True
        self.timer = self.duration
        self.phase = 0
        self.rings = []
        
        # Cria anéis de dentro para fora
        for i in range(7):
            self.rings.append({
                'radius': 0,
                'max_radius': 800 + i * 100,
                'hue': i * 51,  # 360/7 ≈ 51
                'delay': i * 0.1
            })
    
    def update(self, dt: float):
        """Atualiza o efeito"""
        if not self.active:
            return
            
        self.timer -= dt
        self.phase += dt
        
        for ring in self.rings:
            if self.phase > ring['delay']:
                ring['radius'] = min(ring['max_radius'], 
                                    ring['radius'] + dt * 500)
        
        if self.timer <= 0:
            self.active = False
    
    def draw(self, screen: pygame.Surface):
        """Desenha os anéis arco-íris"""
        if not self.active:
            return
        
        center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        
        # Fade out baseado no timer
        alpha_mult = min(1.0, self.timer / 1.0)
        
        for ring in self.rings:
            if ring['radius'] > 10:
                hue = (ring['hue'] + self.phase * 100) % 360
                color = self._hue_to_rgb(hue)
                alpha = int(100 * alpha_mult)
                
                ring_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                pygame.draw.circle(ring_surface, (*color, alpha), 
                                 center, int(ring['radius']), 8)
                screen.blit(ring_surface, (0, 0))
    
    def _hue_to_rgb(self, hue: float) -> Tuple[int, int, int]:
        """Converte hue para RGB"""
        h = hue / 60
        c = 255
        x = int(c * (1 - abs(h % 2 - 1)))
        
        if h < 1:
            return (c, x, 0)
        elif h < 2:
            return (x, c, 0)
        elif h < 3:
            return (0, c, x)
        elif h < 4:
            return (0, x, c)
        elif h < 5:
            return (x, 0, c)
        else:
            return (c, 0, x)


# ═══════════════════════════════════════════════════════════════════════════════
# SISTEMA DE COLISÃO E SEQUÊNCIA
# ═══════════════════════════════════════════════════════════════════════════════

class CollisionSystem:
    """Gerencia colisões e detecção de sequência"""
    
    def __init__(self, sound_system: AmbientSoundSystem, rainbow_effect: RainbowEffect):
        self.sequence_progress = 0
        self.last_hit_number = None
        self.flash_timer = 0
        self.phrase_timer = 0
        self.current_phrase = ""
        self.chaos_triggered = False
        self.sound = sound_system
        self.rainbow = rainbow_effect
        self.combo_count = 0  # Contador de combos para arco-íris
        
    def check_collisions(self, objects: List[FloatingObject]):
        """Verifica colisões entre objetos"""
        for i, obj1 in enumerate(objects):
            for obj2 in objects[i + 1:]:
                self._resolve_collision(obj1, obj2)
    
    def _resolve_collision(self, obj1: FloatingObject, obj2: FloatingObject):
        """Resolve colisão entre dois objetos"""
        direction = obj2.pos - obj1.pos
        distance = direction.magnitude()
        min_dist = obj1.radius + obj2.radius
        
        if distance < min_dist and distance > 0:
            # Verifica sequência se ambos são números
            if (obj1.obj_type == 'number' and obj2.obj_type == 'number' 
                and obj1.collision_cooldown <= 0 and obj2.collision_cooldown <= 0):
                self._check_sequence(obj1, obj2)
                obj1.collision_cooldown = 0.5
                obj2.collision_cooldown = 0.5
            
            # Física de colisão
            overlap = min_dist - distance
            normal = direction.normalize()
            
            # Separação
            obj1.pos = obj1.pos - normal * (overlap / 2)
            obj2.pos = obj2.pos + normal * (overlap / 2)
            
            # Troca de velocidades (colisão elástica simplificada)
            relative_vel = obj1.vel - obj2.vel
            vel_along_normal = relative_vel.x * normal.x + relative_vel.y * normal.y
            
            if vel_along_normal > 0:
                return
            
            restitution = 0.7
            impulse = -(1 + restitution) * vel_along_normal / 2
            
            obj1.vel = obj1.vel + normal * impulse
            obj2.vel = obj2.vel - normal * impulse
    
    def _check_sequence(self, obj1: FloatingObject, obj2: FloatingObject):
        """Verifica se a colisão está na sequência correta"""
        if not isinstance(obj1, NumberBubble) or not isinstance(obj2, NumberBubble):
            return
            
        n1, n2 = obj1.number, obj2.number
        
        # Determina qual é o próximo esperado
        if self.sequence_progress < len(RAYUELA_SEQUENCE) - 1:
            current_expected = RAYUELA_SEQUENCE[self.sequence_progress]
            next_expected = RAYUELA_SEQUENCE[self.sequence_progress + 1]
            
            # Verifica sequência
            if {n1, n2} == {current_expected, next_expected}:
                # Acertou!
                self.sequence_progress += 1
                self.combo_count += 1
                self.flash_timer = 0.3
                obj1.connected = True
                obj2.connected = True
                
                # Som de conexão
                self.sound.play_connect()
                
                # Nova frase poética
                self.current_phrase = random.choice(POETIC_PHRASES)
                self.phrase_timer = 3.0
                
                # Verifica se ativa arco-íris (a cada 3 combos)
                if self.combo_count >= 3:
                    self.combo_count = 0
                    self.rainbow.trigger()
                    self.current_phrase = random.choice(RAINBOW_PHRASES)
                    self.phrase_timer = 4.0
                    self.sound.play_rainbow()
                    
                    # Todos os números ficam em modo arco-íris
                    obj1.rainbow_mode = True
                    obj1.rainbow_timer = 3.0
                    obj2.rainbow_mode = True
                    obj2.rainbow_timer = 3.0
                    
            elif n1 in RAYUELA_SEQUENCE[:10] and n2 in RAYUELA_SEQUENCE[:10]:
                # Ordem errada - CAOS!
                self.chaos_triggered = True
                self.combo_count = 0  # Reset combo
                self.sound.play_chaos()
    
    def update(self, dt: float, objects: List[FloatingObject]):
        """Atualiza timers e aplica caos se necessário"""
        if self.flash_timer > 0:
            self.flash_timer -= dt
        if self.phrase_timer > 0:
            self.phrase_timer -= dt
            
        if self.chaos_triggered:
            for obj in objects:
                obj.trigger_chaos()
            self.chaos_triggered = False
            self.sequence_progress = 0
    
    def draw_effects(self, screen: pygame.Surface, font: pygame.font.Font):
        """Desenha efeitos visuais"""
        # Flash na tela
        if self.flash_timer > 0:
            alpha = int(100 * (self.flash_timer / 0.3))
            flash_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            flash_surface.fill((*FLASH_COLOR, alpha))
            screen.blit(flash_surface, (0, 0))
        
        # Frase poética
        if self.phrase_timer > 0:
            alpha = min(255, int(255 * min(1, self.phrase_timer / 0.5)))
            
            # Fundo semi-transparente para a frase
            phrase_font = pygame.font.SysFont('Consolas', 36)
            text = phrase_font.render(self.current_phrase, True, CYAN_GLOW)
            text.set_alpha(alpha)
            
            # Sombra
            shadow = phrase_font.render(self.current_phrase, True, (20, 20, 25))
            shadow.set_alpha(alpha // 2)
            
            rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100))
            shadow_rect = shadow.get_rect(center=(SCREEN_WIDTH // 2 + 2, SCREEN_HEIGHT - 98))
            
            screen.blit(shadow, shadow_rect)
            screen.blit(text, rect)


# ═══════════════════════════════════════════════════════════════════════════════
# VISUALIZAÇÃO DE FUNDO - ROSA DOS VENTOS
# ═══════════════════════════════════════════════════════════════════════════════

class CompassRose:
    """Rosa dos Ventos no fundo"""
    
    def __init__(self, center_x: int, center_y: int, size: int):
        self.center = (center_x, center_y)
        self.size = size
        self.rotation = 0
        
    def draw(self, screen: pygame.Surface):
        """Desenha a rosa dos ventos esmaecida"""
        cx, cy = self.center
        
        # Círculos concêntricos
        for i in range(3):
            radius = self.size - i * 60
            if radius > 0:
                pygame.draw.circle(screen, COMPASS_GRAY, self.center, radius, 1)
        
        # Pontos cardeais
        directions = [
            (0, -1, 'N'), (0, 1, 'S'), (1, 0, 'E'), (-1, 0, 'O'),
            (0.707, -0.707, 'NE'), (-0.707, -0.707, 'NO'),
            (0.707, 0.707, 'SE'), (-0.707, 0.707, 'SO')
        ]
        
        for dx, dy, label in directions:
            # Linha principal
            length = self.size if len(label) == 1 else self.size * 0.7
            end_x = cx + dx * length
            end_y = cy + dy * length
            
            color = COMPASS_GRAY if len(label) == 1 else (25, 25, 28)
            pygame.draw.line(screen, color, self.center, (end_x, end_y), 1)
            
            # Labels
            if len(label) == 1:
                font = pygame.font.Font(None, 28)
                text = font.render(label, True, (50, 50, 55))
                label_x = cx + dx * (length + 20)
                label_y = cy + dy * (length + 20)
                rect = text.get_rect(center=(label_x, label_y))
                screen.blit(text, rect)
        
        # Setas decorativas nos eixos principais
        arrow_size = 20
        for dx, dy in [(0, -1), (0, 1), (1, 0), (-1, 0)]:
            tip_x = cx + dx * self.size
            tip_y = cy + dy * self.size
            
            # Pontas das setas
            perp_x, perp_y = -dy, dx
            points = [
                (tip_x, tip_y),
                (tip_x - dx * arrow_size + perp_x * arrow_size * 0.3, 
                 tip_y - dy * arrow_size + perp_y * arrow_size * 0.3),
                (tip_x - dx * arrow_size - perp_x * arrow_size * 0.3, 
                 tip_y - dy * arrow_size - perp_y * arrow_size * 0.3)
            ]
            pygame.draw.polygon(screen, COMPASS_GRAY, points, 1)


# ═══════════════════════════════════════════════════════════════════════════════
# CLASSE PRINCIPAL DO JOGO
# ═══════════════════════════════════════════════════════════════════════════════

class VentosAntigravity:
    """Classe principal do jogo"""
    
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Ventos do Quadrante: Antigravity v2.0")
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Fontes
        self.font_mono = pygame.font.SysFont('Consolas', 24)
        self.font_small = pygame.font.SysFont('Consolas', 16)
        self.font_title = pygame.font.SysFont('Consolas', 14)
        
        # Sistema de som
        self.sound_system = AmbientSoundSystem()
        
        # Efeito arco-íris
        self.rainbow_effect = RainbowEffect()
        
        # Componentes do jogo
        self.compass = CompassRose(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, 250)
        self.wind = WindForce()
        self.collision_system = CollisionSystem(self.sound_system, self.rainbow_effect)
        self.objects: List[FloatingObject] = []
        
        # Spawn inicial de objetos
        self._spawn_initial_objects()
        
        # Timer para spawn contínuo
        self.spawn_timer = 0
        self.spawn_interval = 3.0
        
        # Inicia som ambiente
        self.sound_system.start_ambient()
        
    def _spawn_initial_objects(self):
        """Cria objetos iniciais"""
        # Primeiros números da sequência
        numbers_to_spawn = RAYUELA_SEQUENCE[:8]
        
        for i, num in enumerate(numbers_to_spawn):
            angle = (i / len(numbers_to_spawn)) * math.pi * 2
            distance = random.uniform(100, 200)
            x = SCREEN_WIDTH // 2 + math.cos(angle) * distance
            y = SCREEN_HEIGHT // 2 + math.sin(angle) * distance
            self.objects.append(NumberBubble(x, y, num))
        
        # Palavras
        for word in random.sample(HOPELESS_WORDS, 6):
            x = SCREEN_WIDTH // 2 + random.uniform(-300, 300)
            y = SCREEN_HEIGHT // 2 + random.uniform(-200, 200)
            self.objects.append(WordRect(x, y, word))
    
    def _spawn_new_object(self):
        """Spawna novo objeto no centro"""
        if random.random() < 0.6:
            # Número
            available = [n for n in RAYUELA_SEQUENCE[:15] 
                        if not any(isinstance(o, NumberBubble) and o.number == n 
                                  for o in self.objects)]
            if available:
                num = random.choice(available)
                x = SCREEN_WIDTH // 2 + random.uniform(-50, 50)
                y = SCREEN_HEIGHT // 2 + random.uniform(-50, 50)
                self.objects.append(NumberBubble(x, y, num))
        else:
            # Palavra
            word = random.choice(HOPELESS_WORDS)
            x = SCREEN_WIDTH // 2 + random.uniform(-50, 50)
            y = SCREEN_HEIGHT // 2 + random.uniform(-50, 50)
            self.objects.append(WordRect(x, y, word))
        
        # Remove objetos antigos se houver muitos
        if len(self.objects) > 25:
            # Remove o mais antigo que não está conectado
            for obj in self.objects:
                if isinstance(obj, NumberBubble) and not obj.connected:
                    self.objects.remove(obj)
                    break
                elif isinstance(obj, WordRect):
                    self.objects.remove(obj)
                    break
    
    def handle_events(self):
        """Processa eventos"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r:
                    # Reset
                    self.objects.clear()
                    self._spawn_initial_objects()
                    self.collision_system.sequence_progress = 0
                    self.collision_system.combo_count = 0
                elif event.key == pygame.K_m:
                    # Toggle som
                    self.sound_system.toggle()
    
    def update(self, dt: float):
        """Atualiza lógica do jogo"""
        # Atualiza vento
        mouse_pos = pygame.mouse.get_pos()
        mouse_buttons = pygame.mouse.get_pressed()
        self.wind.update(mouse_pos, mouse_buttons)
        
        # Aplica forças e atualiza objetos
        for obj in self.objects:
            self.wind.apply_to_object(obj)
            obj.update(dt)
            obj.check_bounds(SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # Colisões
        self.collision_system.check_collisions(self.objects)
        self.collision_system.update(dt, self.objects)
        
        # Atualiza efeito arco-íris
        self.rainbow_effect.update(dt)
        
        # Spawn timer
        self.spawn_timer += dt
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0
            self._spawn_new_object()
    
    def draw(self):
        """Renderiza o jogo"""
        # Fundo
        self.screen.fill(VOID_BLACK)
        
        # Rosa dos Ventos
        self.compass.draw(self.screen)
        
        # Efeito arco-íris (atrás dos objetos)
        self.rainbow_effect.draw(self.screen)
        
        # Objetos
        for obj in self.objects:
            obj.draw(self.screen, self.font_mono)
        
        # Vento
        self.wind.draw(self.screen)
        
        # Efeitos de colisão
        self.collision_system.draw_effects(self.screen, self.font_mono)
        
        # HUD
        self._draw_hud()
        
        pygame.display.flip()
    
    def _draw_hud(self):
        """Desenha interface"""
        # Título
        title = self.font_title.render("VENTOS DO QUADRANTE: ANTIGRAVITY v2.0", True, (60, 60, 65))
        self.screen.blit(title, (20, 15))
        
        # Progresso da sequência
        progress = f"Sequência: {self.collision_system.sequence_progress}/{len(RAYUELA_SEQUENCE)-1}"
        prog_text = self.font_small.render(progress, True, CYAN_GLOW)
        self.screen.blit(prog_text, (20, SCREEN_HEIGHT - 30))
        
        # Combo
        if self.collision_system.combo_count > 0:
            combo_text = f"Combo: {self.collision_system.combo_count}/3 → Arco-íris"
            combo_render = self.font_small.render(combo_text, True, (200, 150, 255))
            self.screen.blit(combo_render, (20, SCREEN_HEIGHT - 75))
        
        # Próximo número esperado
        if self.collision_system.sequence_progress < len(RAYUELA_SEQUENCE) - 1:
            next_num = RAYUELA_SEQUENCE[self.collision_system.sequence_progress]
            after_num = RAYUELA_SEQUENCE[self.collision_system.sequence_progress + 1]
            hint = f"Conectar: {next_num} → {after_num}"
        else:
            hint = "Sequência completa!"
        hint_text = self.font_small.render(hint, True, WHITE_DIM)
        self.screen.blit(hint_text, (20, SCREEN_HEIGHT - 55))
        
        # Instruções
        sound_status = "ON" if self.sound_system.enabled else "OFF"
        inst1 = self.font_small.render(
            f"[LMB] Atrai  |  [RMB] Repele  |  [R] Reset  |  [M] Som: {sound_status}  |  [ESC] Sair", 
            True, (50, 50, 55))
        self.screen.blit(inst1, (SCREEN_WIDTH - 520, SCREEN_HEIGHT - 30))
        
        # Citação
        quote = self.font_title.render(
            '"Andávamos sem nos procurar, sabendo que andávamos para nos encontrar."', 
            True, (35, 35, 40))
        self.screen.blit(quote, (SCREEN_WIDTH - 520, 15))
    
    def run(self):
        """Loop principal"""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            
            self.handle_events()
            self.update(dt)
            self.draw()
        
        self.sound_system.stop_ambient()
        pygame.quit()


# ═══════════════════════════════════════════════════════════════════════════════
# PONTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("""
    ╔═══════════════════════════════════════════════════════════════════════╗
    ║            VENTOS DO QUADRANTE: ANTIGRAVITY v2.0                      ║
    ╠═══════════════════════════════════════════════════════════════════════╣
    ║                                                                       ║
    ║   Um Jardim de Garfos Forcantes - Inspirado em Rayuela                ║
    ║                                                                       ║
    ║   NOVIDADES v2.0:                                                     ║
    ║   ✦ Trilha sonora ambiente (sons de vento procedurais)                ║
    ║   ✦ Rastros visuais (trails) nos objetos                              ║
    ║   ✦ Mais frases poéticas de Cortázar                                  ║
    ║   ✦ Efeito arco-íris ao completar combos                              ║
    ║                                                                       ║
    ║   CONTROLES:                                                          ║
    ║   • Botão Esquerdo do Mouse: Atrair objetos (Gravidade)               ║
    ║   • Botão Direito do Mouse:  Repelir objetos (Antigravidade)          ║
    ║   • [R] Reiniciar                                                     ║
    ║   • [M] Ligar/Desligar som                                            ║
    ║   • [ESC] Sair                                                        ║
    ║                                                                       ║
    ║   OBJETIVO:                                                           ║
    ║   Conecte os números na ordem da leitura alternativa de Rayuela:      ║
    ║   73 → 1 → 2 → 116 → 3 → 84 → 4 → ...                                 ║
    ║                                                                       ║
    ║   Faça 3 conexões corretas consecutivas para ativar o ARCO-ÍRIS!      ║
    ║                                                                       ║
    ║   "Andávamos sem nos procurar, mas sabendo que andávamos              ║
    ║    para nos encontrar." - Julio Cortázar                              ║
    ║                                                                       ║
    ╚═══════════════════════════════════════════════════════════════════════╝
    """)
    
    game = VentosAntigravity()
    game.run()
