class MinStack {
    constructor() {
        this.stack=[]
        this.stack1=[]
    }

    /**
     * @param {number} val
     * @return {void}
     */
    push(val) {
        if(this.stack1.length===0) this.stack1.push(val)
        else if(val<=this.stack1[this.stack1.length-1]){
            this.stack1.push(val)
        }
        this.stack.push(val)
        
    }

    /**
     * @return {void}
     */
    pop() {
        const elem=this.stack.pop()
        if(elem===this.getMin()){
            this.stack1.pop()
        }
    }

    /**
     * @return {number}
     */
    top() {
        return this.stack[this.stack.length-1]
    }

    /**
     * @return {number}
     */
    getMin() {
        return this.stack1[this.stack1.length-1]
    }
}
