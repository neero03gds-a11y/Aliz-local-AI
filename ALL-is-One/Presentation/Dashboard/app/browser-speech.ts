"use client";

type BrowserSpeechAlternative = { transcript: string };
type BrowserSpeechResult = { isFinal: boolean; 0: BrowserSpeechAlternative; length: number };
type BrowserSpeechEvent = { resultIndex: number; results: ArrayLike<BrowserSpeechResult> };
type BrowserSpeechError = { error?: string; message?: string };

type BrowserSpeechRecognition = {
  lang: string;
  continuous: boolean;
  interimResults: boolean;
  onresult: ((event: BrowserSpeechEvent) => void) | null;
  onerror: ((event: BrowserSpeechError) => void) | null;
  onend: (() => void) | null;
  start(): void;
  stop(): void;
  abort(): void;
};

type BrowserSpeechRecognitionConstructor = new () => BrowserSpeechRecognition;

function recognitionConstructor(): BrowserSpeechRecognitionConstructor | null {
  if (typeof window === "undefined") return null;
  const speechWindow = window as unknown as {
    SpeechRecognition?: BrowserSpeechRecognitionConstructor;
    webkitSpeechRecognition?: BrowserSpeechRecognitionConstructor;
  };
  return speechWindow.SpeechRecognition || speechWindow.webkitSpeechRecognition || null;
}

function readableError(event: BrowserSpeechError): string {
  if (event.error === "not-allowed" || event.error === "service-not-allowed") return "A böngésző mikrofon- vagy beszédfelismerési engedélye hiányzik.";
  if (event.error === "audio-capture") return "A böngésző nem éri el a mikrofont.";
  if (event.error === "no-speech") return "Nem érzékeltem beszédet. Próbáld újra.";
  return event.message || event.error || "A böngésző beszédfelismerése nem sikerült.";
}

export function browserSpeechAvailable(): boolean {
  return recognitionConstructor() !== null;
}

export function transcribeBrowserSpeechOnce(locale = "hu-HU"): Promise<string> {
  const Constructor = recognitionConstructor();
  if (!Constructor) return Promise.reject(new Error("Ez a böngésző nem támogatja a beépített beszédfelismerést."));
  return new Promise((resolve, reject) => {
    const recognition = new Constructor();
    let transcript = "";
    let failure: Error | null = null;
    recognition.lang = locale;
    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.onresult = (event) => {
      for (let index = event.resultIndex; index < event.results.length; index += 1) {
        if (event.results[index].isFinal) transcript += event.results[index][0].transcript;
      }
    };
    recognition.onerror = (event) => { failure = new Error(readableError(event)); };
    recognition.onend = () => {
      const value = transcript.trim();
      if (value) resolve(value);
      else reject(failure || new Error("Nem érkezett felismerhető beszéd."));
    };
    recognition.start();
  });
}

export type BrowserConversationController = {
  pause(): void;
  resume(): void;
  stop(): void;
};

export function startBrowserConversation(
  onFinalTranscript: (text: string) => void,
  onStatus: (message: string) => void,
  locale = "hu-HU",
): BrowserConversationController {
  const Constructor = recognitionConstructor();
  if (!Constructor) throw new Error("Ez a böngésző nem támogatja a folyamatos beszédfelismerést.");
  let recognition: BrowserSpeechRecognition | null = null;
  let active = true;
  let paused = false;

  const begin = () => {
    if (!active || paused) return;
    const current = new Constructor();
    recognition = current;
    current.lang = locale;
    current.continuous = true;
    current.interimResults = false;
    current.onresult = (event) => {
      for (let index = event.resultIndex; index < event.results.length; index += 1) {
        const result = event.results[index];
        const text = result[0]?.transcript?.trim();
        if (result.isFinal && text) onFinalTranscript(text);
      }
    };
    current.onerror = (event) => onStatus(readableError(event));
    current.onend = () => {
      recognition = null;
      if (active && !paused) window.setTimeout(begin, 250);
    };
    current.start();
    onStatus("A beszélgetés aktív; hallgatlak.");
  };

  begin();
  return {
    pause() { paused = true; recognition?.stop(); onStatus("A hangmunkamenet szünetel."); },
    resume() { if (!active) return; paused = false; begin(); },
    stop() { active = false; paused = false; recognition?.abort(); recognition = null; onStatus("A hangmunkamenet leállt."); },
  };
}
