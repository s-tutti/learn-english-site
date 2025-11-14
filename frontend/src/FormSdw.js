import React, { useState } from 'react';

const FormSdw = () => {
  const [formData, setFormData] = useState({
    textInput: '',
    checkboxInput: false,
    pageCode: 'sdw', //Change here
  });

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prevData) => ({
      ...prevData,
      [name]: type === 'checkbox' ? checked : value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      // Send formData to the backend
      const response = await fetch('http://localhost:8765/submit', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData),
      });

      if (response.ok) {
        console.log('Form data sent to the backend-B 8766 successfully!');
      } else {
        console.error('Failed to send form data to the backend.');
      }
    } catch (error) {
      console.error('Error during fetch:', error);
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input type="hidden" name="pageName" />

      <label>
        Text Input:
        <input
          type="text"
          name="textInput"
          value={formData.textInput}
          onChange={handleChange}
        />
      </label>

      <br />

      <label>
        Checkbox:
        <input
          type="checkbox"
          name="checkboxInput"
          checked={formData.checkboxInput}
          onChange={handleChange}
        />
      </label>

      <br />

      <button type="submit">Submit</button>
    </form>
  );
};

// export default Form;
export { FormSdw }; // Export the Form component