import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { projectApi } from "../../api/projectApi";
import ProjectForm from "../../components/forms/ProjectForm";

export default function CreateProject() {
  const navigate = useNavigate();
  const [saving, setSaving] = useState(false);
  async function submit(payload) { setSaving(true); const project = await projectApi.createProject(payload); navigate(`/projects/${project.id}`); }
  return <><h1 className="mb-5 text-2xl font-semibold text-ink">Create Project</h1><ProjectForm onSubmit={submit} saving={saving} /></>;
}

