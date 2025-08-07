export default function Textbox({ title, placeholder, onTyping, stateValue }) {

    const onTypingHandler = (callback, value) => {
        if(callback)
            callback(value);
    };

    return (
        <div className="ml-4 mr-4 mt-3">
            <label className="ml-1">{title}</label>
            <input type="text" value={stateValue} onChange={(e) => onTypingHandler(onTyping, e.target.value)} placeholder={placeholder}
                className="w-full pt-2 pb-2 pl-4 pr-4 border border-gray-300 rounded-xl focus:outline-none focus:ring-0 shadow-md"></input>
        </div>
    )
}