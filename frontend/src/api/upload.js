import { apiRequest } from "./client";

export async function uploadFile(file) {
  const formData = new FormData();
  formData.append("file", file);

  return apiRequest("/upload_doc", {
    method: "POST",
    body: formData,
  });
}
