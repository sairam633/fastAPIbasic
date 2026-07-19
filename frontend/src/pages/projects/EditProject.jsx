import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { projectApi } from "../../api/projectApi";
import { LoadingState } from "../../components/common/DataState";
import ProjectForm from "../../components/forms/ProjectForm";

export default function EditProject() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [project, setProject] = useState(null);
  const [saving, setSaving] = useState(false);
  useEffect(() => { projectApi.getProject(id).then(setProject); }, [id]);
  if (!project) return <LoadingState />;
  async function submit(payload) { setSaving(true); await projectApi.updateProject(id, payload); navigate(`/projects/${id}`); }
  return <><h1 className="mb-5 text-2xl font-semibold text-ink">Edit Project</h1><ProjectForm initial={project} onSubmit={submit} saving={saving} /></>;
}

