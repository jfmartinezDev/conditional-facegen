export default function Combobox({ title, placeholder, options, onSelect, stateValue }) {

    const onSelectHandler = (callback, value) => {
        if(callback)
            callback(value);
    };
    
    return (
        <div className="ml-4 mr-4 mt-3">
            <label className="ml-1">{title}</label>
            <select onChange={(e) => onSelectHandler(onSelect, e.target.value)} placeholder={placeholder} value={stateValue}
                className="w-full pt-2 pb-2 pl-4 pr-4 border border-gray-300 rounded-xl focus:outline-none focus:ring-0 shadow-md">
                {options?.map((option, index) => <option value={option.value} key={index}>{option.label}</option>)}
            </select>
        </div>
    );
}