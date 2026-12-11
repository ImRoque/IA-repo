"""Comparación A/B: Stable Diffusion 1.5 solo vs + LoRA.

Es el generar.py de los apuntes. Se usa si el LoRA se descarga de Colab y se
quiere probar en la PC (con GPU es rapido, en CPU tarda varios minutos).
"""
from pathlib import Path
import torch
from diffusers import StableDiffusionPipeline

MODEL = "stable-diffusion-v1-5/stable-diffusion-v1-5"
LORA_DIR = "./modelo_lora"  # OUTPUT_DIR del entrenamiento
PROMPT = "a house next to a tree on a hill"  # sin decir "lapiz": si B sale a lapiz, el LoRA aprendio el estilo
SEED = 42
STEPS = 30

if torch.cuda.is_available():
    device, dtype = "cuda", torch.float16
elif getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
    device, dtype = "mps", torch.float16  # Mac Apple Silicon (inferencia)
else:
    device, dtype = "cpu", torch.float32

gen = torch.Generator(device=device).manual_seed(SEED)
pipe = StableDiffusionPipeline.from_pretrained(MODEL, torch_dtype=dtype).to(device)

# Experimento A — modelo original
img_a = pipe(PROMPT, num_inference_steps=STEPS, generator=gen).images[0]
img_a.save("comparacion_A_base.png")
print("Guardado comparacion_A_base.png")

# Experimento B — mismo prompt y semilla, con LoRA
gen = torch.Generator(device=device).manual_seed(SEED)
pipe.load_lora_weights(LORA_DIR)
img_b = pipe(PROMPT, num_inference_steps=STEPS, generator=gen).images[0]
img_b.save("comparacion_B_lora.png")
print("Guardado comparacion_B_lora.png")
