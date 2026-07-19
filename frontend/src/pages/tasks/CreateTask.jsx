import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { taskApi } from "../../api/taskApi";
import TaskForm from "../../components/forms/TaskForm";

export default function CreateTask() {
  const navigate = useNavigate();
  const [saving, setSaving] = useState(false);
  async function submit(payload) { setSaving(true); await taskApi.createTask(payload); navigate("/tasks"); }
  return <><h1 className="mb-5 text-2xl font-semibold text-ink">Create Task</h1><TaskForm onSubmit={submit} saving={saving} /></>;
}

