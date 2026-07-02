import api from "./api";

export async function playVoice(text: string) {

  const response = await api.post(
    "/voice/speak",
    null,
    {
      params: { text },
      responseType: "blob",
    }
  );

  const url = URL.createObjectURL(response.data);

  return new Promise<void>((resolve) => {

    const audio = new Audio(url);

    audio.onended = () => {
      URL.revokeObjectURL(url);
      resolve();
    };

    audio.play();

  });
}