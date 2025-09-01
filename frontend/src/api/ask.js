import { apiRequest } from "./client";

export async function askQuestion(question, document = null) {
  const formData = new FormData();
  formData.append("question", question);

  if (document) {
    formData.append("document", document);
  }

  return apiRequest("/ask", {
    method: "POST",
    body: formData,
  });
}
