import {apiRequest} from "./client"

export async function listDocs() {
    return apiRequest("/list_docs")
}