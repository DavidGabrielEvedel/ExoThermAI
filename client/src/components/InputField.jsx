import React from "react";

function InputField({
  label,
  name,
  placeholder,
  formData,
  handleChange,
  icon: Icon,
}) {
  return (
    <div className="input-group">

      <label>

        {Icon && <Icon size={18} strokeWidth={2} />}

        {label}

      </label>

      <input
        type="number"
        name={name}
        placeholder={placeholder}
        value={formData[name]}
        onChange={handleChange}
      />

    </div>
  );
}

export default InputField;