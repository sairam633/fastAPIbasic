import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { taskApi } from "../../api/taskApi";
import { LoadingState } from "../../components/common/DataState";
import TaskForm from "../../components/forms/TaskForm";

export default function EditTask() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [task, setTask] = useState(null);
  const [saving, setSaving] = useState(false);
  useEffect(() => { taskApi.getTask(id).then(setTask); }, [id]);
  if (!task) return <LoadingState />;
  async function submit(payload) { setSaving(true); await taskApi.updateTask(id, payload); navigate("/tasks"); }
  return <><h1 className="mb-5 text-2xl font-semibold text-ink">Edit Task</h1><TaskForm initial={task} onSubmit={submit} saving={saving} /></>;
}

