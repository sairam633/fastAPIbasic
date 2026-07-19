export function formatApiError(error, fallback = "Request failed") {
  const data = error?.response?.data;
  if (!data) return fallback;
  if (typeof data.message === "string" && Array.isArray(data.detail)) {
    const fields = data.detail
      .map((item) => {
        const location = Array.isArray(item.loc) ? item.loc.filter((part) => part !== "body").join(".") : "";
        return location ? `${location}: ${item.msg}` : item.msg;
      })
      .join("; ");
    return fields ? `${data.message}: ${fields}` : data.message;
  }
  if (typeof data.message === "string") return data.message;
  if (Array.isArray(data.detail)) return data.detail.map((item) => item.msg).join("; ");
  return fallback;
}

