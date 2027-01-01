from pathlib import Path
import argparse
import json
import sys

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("task", choices=["image", "speak", "transcribe"])
parser.add_argument("source")
parser.add_argument("output", type=Path)
parser.add_argument("--lang", default="id")
parser.add_argument("--voice", default="M1")
parser.add_argument("--seed", type=int, default=456)
parser.add_argument("--steps", type=int, default=20)
args = parser.parse_args()
if args.output.exists():
    parser.error("Choose a new output filename")
args.output.parent.mkdir(exist_ok=True, parents=True)

if args.task == "speak":
    from supertonic import TTS
    engine = TTS(model_dir=root / "supertonic-3", auto_download=False, intra_op_num_threads=4)
    style = engine.get_voice_style(args.voice)
    audio, duration = engine.synthesize(args.source, voice_style=style, lang=args.lang)
    engine.save_audio(audio, str(args.output))
elif args.task == "transcribe":
    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4,
                         download_root=str(root / "speech-models"), local_files_only=True)
    segments, info = model.transcribe(args.source, language=args.lang, word_timestamps=True)
    words = [vars(word) for segment in segments for word in segment.words]
    args.output.write_text(json.dumps(words, indent=2, ensure_ascii=False))
else:
    sys.path.insert(0, str(root / "ComfyUI"))
    sys.argv = [sys.argv[0], "--offline", "--disable-all-custom-nodes"]
    import comfy.options
    comfy.options.enable_args_parsing()
    import torch
    import nodes
    from PIL import Image
    with torch.inference_mode():
        print("MPS available:", torch.backends.mps.is_available(), flush=True)
        model, clip, vae = nodes.CheckpointLoaderSimple().load_checkpoint("sd15.safetensors")
        encoder = nodes.CLIPTextEncode()
        positive = encoder.encode(clip, args.source)[0]
        negative = encoder.encode(clip, "blurry, text, watermark, low quality")[0]
        latent = nodes.EmptyLatentImage().generate(512, 512, 1)[0]
        samples = nodes.KSampler().sample(model, args.seed, args.steps, 7.0, "euler", "normal",
                                          positive, negative, latent)[0]
        pixels = nodes.VAEDecode().decode(vae, samples)[0][0]
        Image.fromarray((pixels.cpu().clamp(0, 1) * 255).byte().numpy()).save(args.output)
print(args.output)
