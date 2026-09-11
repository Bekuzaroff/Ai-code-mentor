import user from "./user.png"

const ProfilePage = () => {
    return <div className="w-full h-full">
        <div className="flex flex-row ml-5 justify-start">
            <img src={user} className="w-[200px] h-[200px]"/>

            <p className="ml-7 mt-2 text-black  text-[20px]">mail: <span className="font-bold">mail.com</span></p>
        </div>
    </div>
}

export default ProfilePage