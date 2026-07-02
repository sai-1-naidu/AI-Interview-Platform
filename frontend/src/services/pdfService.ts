import api from "./api";

export const downloadReport = async (
  interviewId: number,
  token: string
) => {

  const response = await api.get(
    `/report/${interviewId}/pdf`,
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
      responseType: "blob",
    }
  );

  const url = window.URL.createObjectURL(
    new Blob([response.data])
  );

  const link = document.createElement("a");

  link.href = url;

  link.download = "Nihaa_AI_Report.pdf";

  document.body.appendChild(link);

  link.click();

  link.remove();

  window.URL.revokeObjectURL(url);

};