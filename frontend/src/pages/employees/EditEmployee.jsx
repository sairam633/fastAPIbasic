import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { employeeApi } from "../../api/employeeApi";
import { LoadingState } from "../../components/common/DataState";
import EmployeeForm from "../../components/forms/EmployeeForm";
import { formatApiError } from "../../utils/apiErrors";

export default function EditEmployee() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [employee, setEmployee] = useState(null);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  useEffect(() => { employeeApi.getEmployee(id).then(setEmployee); }, [id]);
  if (!employee) return <LoadingState />;
  async function submit(payload) {
    try {
      setSaving(true);
      setError("");
      await employeeApi.updateEmployee(id, payload);
      navigate(`/employees/${id}`);
    } catch (err) {
      setError(formatApiError(err, "Could not update employee"));
    } finally {
      setSaving(false);
    }
  }
  return <><h1 className="mb-5 text-2xl font-semibold text-ink">Edit Employee</h1>{error && <div className="mb-4 rounded-md border border-red-200 bg-red-50 px-3 py-2 text-sm text-red-700">{error}</div>}<EmployeeForm initial={employee} onSubmit={submit} saving={saving} /></>;
}
