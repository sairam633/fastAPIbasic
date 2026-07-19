import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { employeeApi } from "../../api/employeeApi";
import Badge from "../../components/common/Badge";
import { ErrorState, LoadingState } from "../../components/common/DataState";

export default function EmployeeDetails() {
  const { id } = useParams();
  const [employee, setEmployee] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => { employeeApi.getEmployee(id).then(setEmployee).catch((err) => setError(err.response?.data?.message || "Employee not found")); }, [id]);
  if (error) return <ErrorState message={error} />;
  if (!employee) return <LoadingState />;
  return (
    <section className="rounded-md border border-slate-200 bg-white p-6">
      <h1 className="text-2xl font-semibold text-ink">{employee.first_name} {employee.last_name}</h1>
      <div className="mt-2"><Badge value={employee.status} /></div>
      <dl className="mt-6 grid gap-4 md:grid-cols-2">{Object.entries(employee).map(([key, value]) => <div key={key}><dt className="text-xs uppercase text-slate-500">{key}</dt><dd className="mt-1 text-sm text-slate-800">{String(value ?? "-")}</dd></div>)}</dl>
    </section>
  );
}

