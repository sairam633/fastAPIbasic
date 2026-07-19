import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { employeeApi } from "../../api/employeeApi";
import EmployeeForm from "../../components/forms/EmployeeForm";
import { formatApiError } from "../../utils/apiErrors";

export default function CreateEmployee() {
  const navigate = useNavigate();
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  async function submit(payload) {
    try {
      setSaving(true);
      setError("");
      const employee = await employeeApi.createEmployee(payload);
      navigate(`/employees/${employee.id}`);
    } catch (err) {
      setError(formatApiError(err, "Could not create employee"));
    } finally {
      setSaving(false);
    }
  }
  return <><h1 className="mb-5 text-2xl font-semibold text-ink">Create Employee</h1>{error && <div className="mb-4 rounded-md border border-red-200 bg-red-50 px-3 py-2 text-sm text-red-700">{error}</div>}<EmployeeForm onSubmit={submit} saving={saving} /></>;
}
